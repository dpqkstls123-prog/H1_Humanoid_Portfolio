"""Only added reward; command direction and actual velocity meet in world XY."""
import torch
from mjlab.utils.lab_api.math import quat_apply

def progress_value(command_b, root_quat_w, actual_velocity_w):
    speed = torch.linalg.vector_norm(command_b[:, :2], dim=-1)
    direction_b = torch.cat((command_b[:, :2] / speed.clamp_min(1e-8)[:, None], torch.zeros_like(speed[:, None])), -1)
    direction_w = quat_apply(root_quat_w, direction_b)[:, :2]
    norm = torch.linalg.vector_norm(direction_w, dim=-1)
    direction_w = direction_w / norm.clamp_min(1e-8)[:, None]
    projection = (actual_velocity_w[:, :2] * direction_w).sum(-1)
    return torch.where((speed > 0.1) & (norm > 1e-8), (projection / speed.clamp_min(1e-8)).clamp(-1., 1.), torch.zeros_like(speed))

def forward_progress(env, command_name='twist'):
    robot = env.scene['robot']
    return progress_value(env.command_manager.get_command(command_name), robot.data.root_link_quat_w, robot.data.root_link_lin_vel_w)

if __name__ == '__main__':
    import math,json
    cases=[('전진',[.5,0,0],0,[.5,0,0],1),('후진',[.5,0,0],0,[-.5,0,0],-1),('옆 이동',[.5,0,0],0,[0,.5,0],0),('정지 명령',[0,0,0],0,[.5,0,0],0),('90도 회전 후 명령 방향',[.5,0,0],90,[0,.5,0],1),('제자리',[.5,0,0],0,[0,0,0],0),('과속 상한',[.5,0,0],0,[1.,0,0],1),('정지 경계',[.1,0,0],0,[.5,0,0],0),('90도 회전 후 반대 방향',[.5,0,0],90,[0,-.5,0],-1),('90도 회전 후 옆 방향',[.5,0,0],90,[.5,0,0],0)]
    rows=[]
    for name,c,yaw,v,expected in cases:
        q=[math.cos(math.radians(yaw)/2),0,0,math.sin(math.radians(yaw)/2)]
        got=float(progress_value(torch.tensor([c],dtype=torch.float64),torch.tensor([q],dtype=torch.float64),torch.tensor([v],dtype=torch.float64))[0]);assert abs(got-expected)<1e-7,(name,got,expected)
        rows.append(dict(case=name,command_b=c,yaw_deg=yaw,velocity_w=v,expected=expected,actual=got,passed=True))
    print(json.dumps(rows,ensure_ascii=False,indent=2))
