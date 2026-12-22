"""Render saved evaluation states with the same terrain geometry."""
import argparse
from pathlib import Path

import imageio.v2 as imageio
import robust_eval_core as E

parser = argparse.ArgumentParser()
parser.add_argument("trial", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
terrains = {"flat": ("flat", 0.), "slope8": ("slope", 8.), "slope12": ("slope", 12.),
            "stairs5": ("stairs", .05), "stairs10": ("stairs", .10)}
env = E.NativeOfficial(*terrains[args.trial.parent.name])
camera = E.mujoco.MjvCamera()
camera.azimuth, camera.elevation, camera.distance = 90, -10, 3.8
with E.np.load(args.trial / "replay.npz") as replay:
    with E.mujoco.Renderer(env.m, height=360, width=640) as renderer:
        with imageio.get_writer(args.output, fps=25) as video:
            for qpos, qvel in zip(replay["qpos"][::2], replay["qvel"][::2]):
                env.d.qpos[:], env.d.qvel[:] = qpos, qvel
                E.mujoco.mj_forward(env.m, env.d)
                camera.lookat[:] = qpos[:3]
                renderer.update_scene(env.d, camera=camera)
                video.append_data(renderer.render())
