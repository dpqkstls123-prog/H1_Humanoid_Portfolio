"""One-shot deterministic official-policy evaluation; native MuJoCo + PyTorch CPU."""
import os
os.environ.update(CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MUJOCO_GL='egl',PYOPENGL_PLATFORM='egl',__EGL_VENDOR_LIBRARY_FILENAMES='/usr/share/glvnd/egl_vendor.d/50_mesa.json',EGL_PLATFORM='surfaceless',LIBGL_ALWAYS_SOFTWARE='1',GALLIUM_DRIVER='llvmpipe',LP_NUM_THREADS='1')
import sys,json,math,csv,hashlib,dataclasses,time,copy
from pathlib import Path
from types import SimpleNamespace as NS
REPO=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(REPO))
import numpy as np,torch,mujoco
from tensordict import TensorDict
from mjlab.scene import Scene
from src.tasks.velocity.config.h1_2.env_cfgs import unitree_h1_2_rough_env_cfg
from src.tasks.velocity.config.h1_2.rl_cfg import unitree_h1_2_ppo_runner_cfg
from mjlab.utils.lab_api.string import resolve_matching_names_values
from rsl_rl.models import MLPModel
torch.set_num_threads(1);torch.set_num_interop_threads(1)
assert not torch.cuda.is_available()

def dump(p,obj):Path(p).write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False))
def csv_write(p,records):
 if records:
  with Path(p).open('w',newline='',encoding='utf-8-sig') as f:
   writer=csv.DictWriter(f,fieldnames=list(records[0]));writer.writeheader();writer.writerows(records)
def pitch_yaw(q):
 w,x,y,z=q;return math.degrees(math.asin(float(np.clip(2*(w*y-z*x),-1,1)))),math.degrees(math.atan2(2*(w*z+x*y),1-2*(y*y+z*z)))
def mean(x):return float(np.mean(x)) if x else None

def ramp(spec,angle):
 floor=spec.geom('terrain');height=20*math.tan(math.radians(angle));verts=[]
 for bottom in [True,False]:
  for x in [3.,23.]:
   for y in [-4.,4.]:verts.extend([x,y,-.2 if bottom else (x-3)*math.tan(math.radians(angle))])
 spec.add_mesh(name='approach_ramp_mesh',uservert=verts)
 params={k:copy.copy(getattr(floor,k)) for k in ['friction','solref','solimp','margin','gap','solmix','condim','contype','conaffinity','priority']}
 spec.worldbody.add_geom(name='approach_ramp',type=mujoco.mjtGeom.mjGEOM_MESH,meshname='approach_ramp_mesh',group=0,rgba=[.42,.58,.62,1],**params)

def geometry(condition,value):
 def apply(spec):
  if condition=='slope':ramp(spec,value)
  elif condition=='stairs':
   for k in range(36):
    h=(k+1)*value;spec.worldbody.add_geom(name=f'fixed_step_{k}',type=mujoco.mjtGeom.mjGEOM_BOX,size=[.15,2.,h/2],pos=[1+k*.3+.15,0,h/2],rgba=[.4,.5,.6,1])
 return apply

class NativeOfficial:
 def __init__(self,condition='flat',value=0.):
  self.condition=condition;self.value=value;self.cfg=unitree_h1_2_rough_env_cfg();c=self.cfg;c.scene.num_envs=1;c.scene.terrain.terrain_type='plane';c.scene.terrain.terrain_generator=None;c.scene.spec_fn=geometry(condition,value)
  self.scene=Scene(c.scene,device='cpu');self.m=self.scene.compile();c.sim.mujoco.apply(self.m)
  self.d=mujoco.MjData(self.m);mujoco.mj_resetDataKeyframe(self.m,self.d,0)
  self.q0=self.d.qpos[7:].copy();self.d.qpos[:3]=[0,0,1.03];self.d.qpos[3:7]=[1,0,0,0];self.d.qvel[:]=0
  self.robot=self.scene['robot'];self.names=list(self.robot.joint_names);self.joint_ids=np.array([self.m.joint('robot/'+name).id for name in self.names]);self.qids=self.m.jnt_qposadr[self.joint_ids];self.vids=self.m.jnt_dofadr[self.joint_ids]
  assert len(self.names)==27 and np.array_equal(self.qids,np.arange(7,34))
  self.scale=np.ones(27);indices,_,values=resolve_matching_names_values(c.actions['joint_pos'].scale,self.names);self.scale[indices]=values
  self.act_joints=np.array([self.names.index(mujoco.mj_id2name(self.m,mujoco.mjtObj.mjOBJ_JOINT,int(j)).removeprefix('robot/')) for j in self.m.actuator_trnid[:,0]])
  self.previous=np.zeros(27);self.steps=0;self.command=torch.tensor([[.5,0.,0.]],dtype=torch.float32);self.d.ctrl[:]=self.q0[self.act_joints]
  self.pelvis=self.m.body('robot/pelvis').id;self.torso=self.m.body('robot/torso_link').id;self.feet_ids=[self.m.body('robot/'+s+'_ankle_roll_link').id for s in ['left','right']];self.feet_geoms=[set(np.flatnonzero(self.m.geom_bodyid==bid)) for bid in self.feet_ids]
  self.knee_qids=[int(self.m.joint('robot/'+s+'_knee_joint').qposadr[0]) for s in ['left','right']]
  self.terrain_geoms={i for i in range(self.m.ngeom) if not mujoco.mj_id2name(self.m,mujoco.mjtObj.mjOBJ_BODY,int(self.m.geom_bodyid[i])).startswith('robot/')}
  # Native metric rays isolate the ground without modifying the original geom groups used by policy rays.
  self.metric_model=copy.copy(self.m)
  self.metric_model.geom_group[:]=5
  for i in self.terrain_geoms:self.metric_model.geom_group[i]=0
  self.metric_data=mujoco.MjData(self.metric_model)
  self.ray=self.scene['terrain_scan'];self.offsets=self.ray.cfg.pattern.generate_rays(self.m,'cpu')[0].numpy();self.groups=np.array([int(i in self.ray.cfg.include_geom_groups) for i in range(6)],dtype=np.uint8)
  self.view={name:sensor for name,sensor in self.scene.sensors.items()};self.asset=NS(data=NS());self.view['robot']=self.asset
  self.env=NS(scene=self.view,num_envs=1,device='cpu',step_dt=c.decimation*c.sim.mujoco.timestep,episode_length_buf=torch.zeros(1,dtype=torch.long),action_manager=NS(action=torch.zeros((1,27))),command_manager=NS(get_command=lambda name:self.command))
  self.terms=c.observations['actor'].terms;self.obs_dims={};mujoco.mj_forward(self.m,self.d);self.sync_metric();self.start=self.d.qpos[:3].copy();self.last_feet=self.feet().copy()
 def sync_metric(self):
  self.metric_data.qpos[:]=self.d.qpos;self.metric_data.qvel[:]=self.d.qvel;mujoco.mj_forward(self.metric_model,self.metric_data)
 def feet(self):return np.array([self.d.xpos[b]+self.d.xmat[b].reshape(3,3)@np.array([.04,0,-.045]) for b in self.feet_ids])
 def ground(self,p):
  origin=np.array(p,dtype=float)+[0,0,.5];gid=np.zeros(1,dtype=np.int32);dist=mujoco.mj_ray(self.metric_model,self.metric_data,origin,np.array([0.,0.,-1.]),np.array([1,0,0,0,0,0],dtype=np.uint8),1,-1,gid)
  return float(origin[2]-dist) if dist>=0 else float('nan')
 def observation(self):
  d=self.d;_,yawdeg=pitch_yaw(d.xquat[self.pelvis]);yaw=math.radians(yawdeg);self.command[0,2]=np.clip(-.5*yaw,-1,1)
  gravity=d.xmat[self.pelvis].reshape(3,3).T@np.array([0.,0.,-1.])
  a=self.asset.data;a.default_joint_pos=torch.tensor(self.q0,dtype=torch.float32)[None];a.default_joint_vel=torch.zeros((1,27));a.joint_pos=torch.tensor(d.qpos[self.qids],dtype=torch.float32)[None];a.joint_vel=torch.tensor(d.qvel[self.vids],dtype=torch.float32)[None];a.projected_gravity_b=torch.tensor(gravity,dtype=torch.float32)[None]
  self.env.episode_length_buf[:]=self.steps;self.env.action_manager.action[:]=torch.tensor(self.previous,dtype=torch.float32)
  imu=self.view['robot/imu_ang_vel'];imu._cached_data=torch.tensor(d.sensor('robot/imu_ang_vel').data,dtype=torch.float32)[None];imu._cache_valid=True
  co,si=math.cos(yaw),math.sin(yaw);rot=np.array([[co,-si,0],[si,co,0],[0,0,1.]])
  origins=d.xpos[self.pelvis]+self.offsets@rot.T;distances=[];hits=[];gid=np.zeros(1,dtype=np.int32)
  for origin in origins:
   distance=mujoco.mj_ray(self.m,d,origin,np.array([0.,0.,-1.]),self.groups,1,self.pelvis,gid)
   if distance>self.ray.cfg.max_distance:distance=-1.
   distances.append(distance);hits.append(origin+np.array([0,0,-max(0,distance)]))
  self.ray._cached_data=NS(pos_w=torch.tensor(d.xpos[self.pelvis],dtype=torch.float32)[None],hit_pos_w=torch.tensor(np.array(hits),dtype=torch.float32)[None],distances=torch.tensor(distances,dtype=torch.float32)[None]);self.ray._cache_valid=True
  pieces=[]
  for name,term in self.terms.items():
   value=term.func(self.env,**term.params).clone()
   if self.cfg.observations['actor'].enable_corruption and term.noise is not None:value=term.noise.apply(value)
   if term.clip is not None:value=value.clamp(*term.clip)
   if term.scale is not None:value=value*torch.as_tensor(term.scale)
   self.obs_dims[name]=value.shape[-1];pieces.append(value)
  obs=torch.cat(pieces,-1);assert obs.shape==(1,279) and torch.isfinite(obs).all()
  return TensorDict({'actor':obs},batch_size=[1])
 def step(self,action):
  self.previous=np.asarray(action);target=self.q0+self.scale*self.previous;self.d.ctrl[:]=target[self.act_joints]
  for _ in range(self.cfg.decimation):mujoco.mj_step(self.m,self.d)
  self.steps+=1;mujoco.mj_forward(self.m,self.d);self.sync_metric()
  assert np.isfinite(self.d.qpos).all() and np.isfinite(self.d.qvel).all()
  gravity=self.d.xmat[self.pelvis].reshape(3,3).T@np.array([0.,0.,-1.]);return gravity[2]>-math.cos(math.radians(70))
 def measurements(self):
  feet=self.feet();clearances=np.array([p[2]-self.ground(p) for p in feet]);speed=np.linalg.norm((feet-self.last_feet)[:,:2]/self.env.step_dt,axis=1);self.last_feet=feet.copy();contacts=np.zeros(2,dtype=bool);loaded_height=0.
  for i,ct in enumerate(self.d.contact):
   for side,gs in enumerate(self.feet_geoms):
    if (ct.geom1 in gs and ct.geom2 in self.terrain_geoms) or (ct.geom2 in gs and ct.geom1 in self.terrain_geoms):
     contacts[side]=True;force=np.zeros(6);mujoco.mj_contactForce(self.m,self.d,i,force)
     if force[0]>1:loaded_height=max(loaded_height,float(ct.pos[2]))
  return clearances,speed,contacts,loaded_height

payload=None

def policy_for(ob):
 cfg=dataclasses.asdict(unitree_h1_2_ppo_runner_cfg());kwargs=cfg['actor'];kwargs.pop('class_name',None)
 for k in ['cnn_cfg']:
  kwargs.pop(k,None)
 model=MLPModel(ob,cfg['obs_groups'],'actor',27,**kwargs);model.load_state_dict(payload['actor_state_dict']);model.eval();return model

