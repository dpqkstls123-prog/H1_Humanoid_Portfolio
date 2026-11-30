import os
os.environ.update(CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
import sys,time,json,hashlib,gc,math,csv,argparse,copy
from pathlib import Path
import robust_eval_core as E
from mjlab.managers.observation_manager import ObservationManager
P = argparse.ArgumentParser()
P.add_argument("checkpoint", type=Path)
P.add_argument("output", type=Path)
P.add_argument("--seeds", default="12345,12346,12347,12348,12349,22345,22346,22347,22348,22349,22350,22351,22352,22353,22354")
P.add_argument("--conditions", nargs="+", choices=("flat", "slope8", "slope12", "stairs5", "stairs10"), default=["flat", "slope8", "slope12", "stairs5", "stairs10"])
P.add_argument("--validate", action="store_true")
P.add_argument("--save-replay", action="store_true")
args = P.parse_args()
seeds = list(dict.fromkeys(int(x) for x in args.seeds.split(",")))
CP = args.checkpoint.resolve(strict=True)
checkpoint_label = int(CP.stem.split("_")[-1])
digest = hashlib.sha256(CP.read_bytes()).hexdigest()
ROOT = args.output.resolve()
ROOT.mkdir(parents=True, exist_ok=False)
E.payload = E.torch.load(CP, map_location="cpu", weights_only=False)
completed = int(E.payload["infos"]["completed_iterations"])
dummy = E.TensorDict({"actor": E.torch.zeros((1, 279))}, batch_size=[1])
policy = E.policy_for(dummy)
policy.requires_grad_(False)
THRESHOLDS = dict(flat=.3, slope8=2., slope12=1., stairs5=.2, stairs10=.2)
ALL_CONDITIONS = [("flat", "flat", 0., 500), ("slope8", "slope", 8., 1500),
                  ("slope12", "slope", 12., 1500), ("stairs5", "stairs", .05, 1000),
                  ("stairs10", "stairs", .10, 1000)]
CONDITIONS = [item for item in ALL_CONDITIONS if item[0] in args.conditions]
def dump(p,x):
 p=Path(p);tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(x,indent=2,ensure_ascii=False,allow_nan=False));tmp.replace(p)
def reset(e,seed):
 rng=E.np.random.default_rng(seed);xy=rng.uniform(-.1,.1,2);yaw=float(rng.uniform(-math.radians(5),math.radians(5)));leg=[i for i,n in enumerate(e.names) if any(token in n for token in ['_hip_','_knee_','_ankle_'])];assert len(leg)==12;dq=rng.uniform(-.02,.02,12)
 E.mujoco.mj_resetDataKeyframe(e.m,e.d,0);e.d.qpos[:3]=[xy[0],xy[1],1.03];e.d.qpos[3:7]=[math.cos(yaw/2),0,0,math.sin(yaw/2)];e.d.qpos[e.qids[leg]]+=dq;e.d.qvel[:]=0;e.d.ctrl[:]=e.q0[e.act_joints];e.previous=E.np.zeros(27);e.steps=0;e.env.episode_length_buf[:]=0;e.env.action_manager.action[:]=0;E.mujoco.mj_forward(e.m,e.d);e.sync_metric();e.start=e.d.qpos[:3].copy();e.last_feet=e.feet().copy();policy.reset();E.torch.manual_seed(seed)
 return {'seed':seed,'x_offset_m':float(xy[0]),'y_offset_m':float(xy[1]),'yaw_deg':math.degrees(yaw),'leg_joint_names':[e.names[i] for i in leg],'leg_offsets_rad':dq.tolist(),'initial_qpos':e.d.qpos.tolist(),'initial_qpos_sha256':hashlib.sha256(e.d.qpos.tobytes()).hexdigest(),'torch_rng_before_first_obs_sha256':hashlib.sha256(E.torch.get_rng_state().numpy().tobytes()).hexdigest()}
def validate():
 e=E.NativeOfficial('flat',0.);perturb=reset(e,seeds[0]);before=E.torch.get_rng_state().clone();direct=e.observation()['actor'];after=E.torch.get_rng_state().clone();group=copy.deepcopy(e.cfg.observations['actor']);assert group.enable_corruption;manager=ObservationManager({'actor':group},e.env);E.torch.set_rng_state(before);official=manager.compute(update_history=True)['actor'];difference=float((direct-official).abs().max());assert difference<1e-6;assert E.torch.equal(E.torch.get_rng_state(),after)
 noise={name:{'type':type(term.noise).__name__,'min':term.noise.n_min,'max':term.noise.n_max,'operation':term.noise.operation} for name,term in e.terms.items() if term.noise is not None};assert len(noise)==5
 dump(ROOT/'observation_noise_validation.json',{'max_abs_error_vs_official_manager':difference,'noise_rng_consumption_identical':True,'noise':noise,'noise_before_clip_and_scale':True,'CUDA_VISIBLE_DEVICES':os.environ['CUDA_VISIBLE_DEVICES'],'torch_cuda_available':E.torch.cuda.is_available(),'physical_timestep_s':e.m.opt.timestep,'decimation':e.cfg.decimation,'ccd':e.m.opt.ccd_iterations,'initial_perturbation_example':perturb});del e;gc.collect();print('OFFICIAL_NOISE_VALIDATED',flush=True)
if args.validate:validate()
jobstart=time.perf_counter();made=0;reused=0;timings=[]
for label,condition,value,steps in CONDITIONS:
 remaining=[seed for seed in seeds if not (ROOT/'trials'/str(checkpoint_label)/label/str(seed)/'result.json').exists()]
 if not remaining:reused+=len(seeds);continue
 setup=time.perf_counter();e=E.NativeOfficial(condition,value);setup_s=time.perf_counter()-setup;assert e.cfg.observations['actor'].enable_corruption
 for seed in seeds:
  dest=ROOT/'trials'/str(checkpoint_label)/label/str(seed);dest.mkdir(parents=True,exist_ok=True)
  if (dest/'result.json').exists():reused+=1;continue
  begin=time.perf_counter();perturb=reset(e,seed);ob=e.observation();noise_state=hashlib.sha256(E.torch.get_rng_state().numpy().tobytes()).hexdigest();qs=[e.d.qpos.copy()];vs=[e.d.qvel.copy()];trace=[];entry=None;fell=False;fall_time=None;maximum_height=0.;previous_x=float(e.d.qpos[0]);peak=None
  for step in range(steps):
   with E.torch.inference_mode():action=E.np.zeros(27) if step==0 else policy(ob).numpy()[0]
   done=e.step(action);ob=e.observation();t=(step+1)*.02;x=float(e.d.qpos[0]);y=float(e.d.qpos[1]);on=3<=x<=23 and abs(y)<=4;ground=e.ground(e.d.qpos[:3]);assert math.isfinite(ground);maximum_height=max(maximum_height,ground)
   if condition=='slope':
    if entry is None and on:entry=t-.02+.02*(3-previous_x)/max(x-previous_x,1e-12) if previous_x<3 else t
    if on:peak=max(0. if peak is None else peak,(x-3)/math.cos(math.radians(value)))
   trace.append({'time_s':t,'x_m':x,'y_m':y,'z_m':float(e.d.qpos[2]),'vx_world_mps':float(e.d.qvel[0]),'terrain_under_base_m':ground,'on_slope':on if condition=='slope' else False,'command_vx_mps':float(e.command[0,0]),'command_yaw_radps':float(e.command[0,2])});qs.append(e.d.qpos.copy());vs.append(e.d.qvel.copy());previous_x=x
   if done:fell=True;fall_time=t;break
  duration=len(trace)*.02;forward=float(e.d.qpos[0]-e.start[0]);velocity=forward/duration;raw_net=(float(e.d.qpos[0])-3)/math.cos(math.radians(value)) if condition=='slope' and entry is not None else None;metric=velocity if condition=='flat' else ((raw_net if raw_net is not None else 0.) if condition=='slope' else maximum_height);threshold=THRESHOLDS[label];passed=metric>=threshold and not fell
  if args.save_replay: E.np.savez_compressed(dest/'replay.npz',qpos=E.np.array(qs),qvel=E.np.array(vs),dt=.02);E.csv_write(dest/'trace.csv',trace);dump(dest/'perturbation.json',perturb)
  result={'checkpoint_label':checkpoint_label,'checkpoint_path':str(CP),'checkpoint_sha256':digest,'actual_completed_updates':completed,'condition':label,'seed':seed,'metric':float(metric),'threshold':threshold,'passed':bool(passed),'fell':fell,'fall_time_s':fall_time,'duration_s':duration,'forward_distance_m':forward,'mean_forward_velocity_mps':velocity,'slope_entered':entry is not None if condition=='slope' else None,'slope_entry_time_s':entry,'slope_net_surface_m':raw_net,'slope_peak_surface_m':peak,'maximum_terrain_under_base_m':maximum_height,'final_lateral_m':float(e.d.qpos[1]-e.start[1]),'initial_qpos_sha256':perturb['initial_qpos_sha256'],'initial_noise_rng_after_obs_sha256':noise_state,'official_observation_noise':True,'wall_s':time.perf_counter()-begin,'environment_setup_s':setup_s,'policy_device':str(next(policy.parameters()).device)};dump(dest/'result.json',result);timings.append(result['wall_s']);made+=1;print('TRIAL',checkpoint_label,label,seed,'metric',round(metric,4),'pass',passed,'fall',fell,'seconds',round(result['wall_s'],2),flush=True)
 del e;gc.collect()
dump(ROOT/f'job_{checkpoint_label}_{len(seeds)}seeds.json',{'checkpoint':checkpoint_label,'seeds':seeds,'new_trials':made,'reused_trials':reused,'job_wall_s':time.perf_counter()-jobstart,'sum_trial_s':sum(timings),'CPU_threads':1,'no_training':True});print('JOB_COMPLETE',checkpoint_label,flush=True)
