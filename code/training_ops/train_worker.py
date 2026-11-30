import os,sys,json,time,statistics,dataclasses,inspect,signal,datetime,importlib.metadata,subprocess,shutil
from pathlib import Path
REPO=Path(__file__).resolve().parent.parent
os.environ.update(PYTHONDONTWRITEBYTECODE='1',CUDA_VISIBLE_DEVICES='0',MUJOCO_GL='egl',WANDB_MODE='disabled')
sys.path.insert(0,str(REPO))
import torch,mjlab.tasks,src.tasks
import scripts.train as official
from rsl_rl.utils.logger import Logger
from src.tasks.velocity.rl.runner import VelocityOnPolicyRunner
import argparse
from training_config import configure

parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=("snapshot", "train", "bench"))
parser.add_argument("variant", choices=("official", "progress", "control"))
parser.add_argument("num_envs", type=int)
parser.add_argument("output", type=lambda p: Path(p).resolve())
parser.add_argument("--resume", type=lambda p: str(Path(p).resolve()))
parser.add_argument("--target", type=int)
args = parser.parse_args()
MODE, N, OUT, RESUME = args.mode, args.num_envs, args.output, args.resume
TARGET = 20 if MODE == "bench" else (args.target or (40000 if args.variant == "official" else 46001))
if N < 1 or TARGET < 1:
    parser.error("num_envs and target must be positive")
os.chdir(REPO)
OUT.mkdir(parents=True, exist_ok=True)
END=float("inf")
def serial(v):
 if dataclasses.is_dataclass(v):return {f.name:serial(getattr(v,f.name)) for f in dataclasses.fields(v)}
 if isinstance(v,dict):return {str(k):serial(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [serial(x) for x in v]
 if callable(v):return v.__module__+'.'+v.__qualname__
 if isinstance(v,(str,int,float,bool,type(None))):return v
 return str(v)
def write(p,o):
 p=Path(p);t=p.with_suffix('.tmp');t.write_text(json.dumps(o,ensure_ascii=False,indent=2,allow_nan=False));t.replace(p)
cfg=official.TrainConfig.from_task('Unitree-H1_2-Rough'); original=serial(cfg)
configure(cfg, args.variant, N, TARGET)
snap={'task':'Unitree-H1_2-Rough','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip(),'original':original,'effective':serial(cfg),'num_envs':N,'ccd_iterations':cfg.env.sim.mujoco.ccd_iterations,'max_iterations':cfg.agent.max_iterations,'save_interval':cfg.agent.save_interval,'rewards':serial(cfg.env.rewards),'versions':{k:importlib.metadata.version(k) for k in ['mjlab','mujoco','mujoco-warp','torch','rsl-rl-lib','wandb','pydantic']},'python':sys.version,'resume':RESUME,'mode':MODE}
write(OUT/'config_snapshot.json',snap)
if MODE=='snapshot':sys.exit(0)
class Stopped(Exception):pass
stop=False
signal.signal(signal.SIGTERM,lambda *a:globals().__setitem__('stop',True))
signal.signal(signal.SIGINT,lambda *a:globals().__setitem__('stop',True))
ref=None;rows=[];counts={'done':0,'fall':0};start=time.time();last_log_time=None
old_step=Logger.process_env_step
old_log=Logger.log
old_learn=VelocityOnPolicyRunner.learn
old_save=VelocityOnPolicyRunner.save

def step(self,rewards,dones,extras,intrinsic_rewards=None):
 counts['done']+=int(dones.sum().item())
 e=ref.env.unwrapped
 if hasattr(e,'termination_manager'):
  counts['fall']+=int(e.termination_manager.terminated.sum().item())
 return old_step(self,rewards,dones,extras,intrinsic_rewards)
def log(self,*a,**kw):
 global last_log_time
 torch.cuda.synchronize();clock_now=time.perf_counter()
 v=inspect.signature(old_log).bind(self,*a,**kw).arguments
 elapsed=float(v['collect_time'])+float(v['learn_time']) if last_log_time is None else clock_now-last_log_time
 last_log_time=clock_now
 row={'time':datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(),'completed_iterations':int(v['it'])+1,'samples_s':N*24/elapsed,'iteration_s':elapsed,'reward':statistics.mean(self.rewbuffer) if self.rewbuffer else None,'episode_length':statistics.mean(self.lenbuffer) if self.lenbuffer else None,'fall_ratio':counts['fall']/counts['done'] if counts['done'] else None,'terrain_level':float(ref.env.unwrapped.scene.terrain.terrain_levels.float().mean()),'wall_s':time.time()-start,'checkpoint_label':int(v['it'])}
 for value in row.values():
  if isinstance(value,float) and not __import__('math').isfinite(value):raise RuntimeError('NaN/Inf in training metrics')
 reward_terms={}
 for key in (self.ep_extras[0] if self.ep_extras else {}):
  if key.startswith('Episode_Reward/'):
   values=[torch.as_tensor(x[key],device=self.device).flatten() for x in self.ep_extras if key in x]
   reward_terms[key]=float(torch.cat(values).mean())
 row['reward_terms']=reward_terms
 assert all(__import__('math').isfinite(x) for x in reward_terms.values())
 rows.append(row);write(OUT/'progress.json',row)
 with (OUT/'metrics.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
 counts.update(done=0,fall=0)
 result=old_log(self,*a,**kw)
 if MODE=='bench' and len(rows)>=20:
  write(OUT/'benchmark.json',{'num_envs':N,'iterations':len(rows),'samples_s':N*24*len(rows[2:])/sum(r['iteration_s'] for r in rows[2:]),'iteration_s':statistics.mean(r['iteration_s'] for r in rows[2:]),'wall_s':time.time()-start,'checkpoint_label':int(v['it'])})
  raise Stopped()
 if MODE=='train' and (stop or time.time()>=END or min(shutil.disk_usage(OUT).free, shutil.disk_usage('/mnt/c' if Path('/mnt/c').exists() else OUT).free)<5_000_000_000):
  ref.save(str(OUT/f'model_{v["it"]}.pt'),{'completed_iterations':int(v['it'])+1,'stop_reason':'deadline_or_signal'})
  write(OUT/'stopped.json',row);raise Stopped()
 return result
class ObservedRunner(VelocityOnPolicyRunner):
 def __init__(self,*a,**kw):
  global ref
  super().__init__(*a,**kw);ref=self
 def save(self,path,infos=None):
  infos={**(infos or {}),'completed_iterations':self.current_learning_iteration+1}
  tmp=str(Path(path).with_suffix('.partial.pt'))
  old_save(self,tmp,infos);Path(tmp).replace(path)
  write(OUT/'last_checkpoint.json',{'path':path,'completed_iterations':self.current_learning_iteration+1})
 def learn(self,num_learning_iterations,init_at_random_ep_len=False):
  if RESUME:
   info=self.load(RESUME,map_location='cuda:0');self.current_learning_iteration=int(info['completed_iterations'])
   source=torch.load(RESUME,map_location='cpu',weights_only=False);restored=self.alg.save()
   def identical(a,b):
    if isinstance(a,torch.Tensor):return isinstance(b,torch.Tensor) and torch.equal(a.cpu(),b.cpu())
    if isinstance(a,dict):return a.keys()==b.keys() and all(identical(a[k],b[k]) for k in a)
    if isinstance(a,(list,tuple)):return len(a)==len(b) and all(identical(x,y) for x,y in zip(a,b))
    return a==b
   proof={k:identical(source[k],restored[k]) for k in ['actor_state_dict','critic_state_dict','optimizer_state_dict']};assert all(proof.values()),proof
   write(OUT/'restore_validation.json',{'checkpoint':RESUME,'restored_exactly':proof,'actor_includes_observation_normalization':any('normalizer' in k for k in source['actor_state_dict']),'initial_completed_iterations':self.current_learning_iteration,'target_completed_iterations':TARGET})
   del source,restored
   self.alg.learning_rate=float(self.alg.optimizer.param_groups[0]['lr'])
  remaining=TARGET-self.current_learning_iteration
  if remaining <= 0: raise ValueError("Checkpoint has already reached the target")
  return old_learn(self,remaining,init_at_random_ep_len)
Logger.log=log;Logger.process_env_step=step
official.load_runner_cls=lambda task:ObservedRunner
try:official.run_train('Unitree-H1_2-Rough',cfg,OUT)
except Stopped:pass
except BaseException:
 import traceback
 (OUT/'error.txt').write_text(traceback.format_exc());raise
finally:
 if torch.cuda.is_available():torch.cuda.synchronize()
