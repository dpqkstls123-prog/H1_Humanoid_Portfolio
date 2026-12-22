import mujoco
import mujoco_warp as mjw
import torch
import warp as wp

assert torch.version.cuda == "12.8", torch.version.cuda
assert torch.cuda.is_available()
name = torch.cuda.get_device_name()
capability = torch.cuda.get_device_capability()
assert "5060 Ti" in name and capability == (12, 0), (name, capability)
a = torch.eye(16, device="cuda")
assert torch.equal(a @ a, a)
torch.cuda.synchronize()
print(f"PyTorch {torch.__version__}, CUDA {torch.version.cuda}, {name}, SM {capability}")
model = mujoco.MjModel.from_xml_string(
    '<mujoco><worldbody><body><freejoint/><geom type="sphere" size=".1" mass="1"/>'
    '</body></worldbody></mujoco>'
)
wp.init()
with wp.ScopedDevice("cuda:0"):
    gpu_model = mjw.put_model(model)
    data = mjw.make_data(model)
    mjw.step(gpu_model, data)
    wp.synchronize()
    velocity = float(data.qvel.numpy()[0, 2])
    assert velocity < 0, velocity
print(f"MuJoCo Warp 중력 한 스텝 통과, z 속도 {velocity:.6f} m/s")
