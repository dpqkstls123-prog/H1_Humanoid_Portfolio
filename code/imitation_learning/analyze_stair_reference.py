"""Measure the first complete upward swing in each prepared KIT reference."""

import csv
import json
import sys
from pathlib import Path

import mujoco
import numpy as np
from scipy.spatial.transform import Rotation

root = Path(__file__).resolve().parents[1]
prepared = root.parent / "h1_mimic/prepared"
model = mujoco.MjModel.from_xml_path(str(
    root / "unitree_rl_mjlab/src/assets/robots/unitree_h1_2/xmls/h1_2.xml"
))
rows = []
curves = []
heights = []
for index in range(1, 4):
    path = prepared / f"stairs-{index}.npz"
    metadata = json.loads(path.with_suffix(".json").read_text())
    stair = metadata["stairs"]
    with np.load(path, allow_pickle=False) as motion:
        angles = motion["joint_pos"]
        candidates = []
        for side in ("left", "right"):
            ankle = model.body(f"{side}_ankle_roll_link").id - 1
            rotation = Rotation.from_quat(motion["body_quat_w"][:, ankle], scalar_first=True)
            sole = motion["body_pos_w"][:, ankle] + rotation.apply([.04, 0, -.047])
            level = np.clip(np.floor((sole[:, 0] - stair["first"]) / stair["tread"]) + 1,
                            0, stair["count"]).astype(int)
            clearance = sole[:, 2] - level * stair["height"]
            speed = np.linalg.norm(np.gradient(sole, .02, axis=0), axis=1)
            support = np.flatnonzero((abs(clearance) <= .035) & (speed <= .18))
            for takeoff, landing in zip(support[:-1], support[1:]):
                if level[landing] == level[takeoff] + 1 and landing - takeoff >= 8:
                    candidates.append((landing, takeoff, side, clearance))
        landing, takeoff, side, clearance = min(candidates, key=lambda step: step[:2])
        swing = slice(takeoff, landing + 1)
        knee = np.rad2deg(angles[swing, model.joint(f"{side}_knee_joint").id - 1])
        hip = -np.rad2deg(angles[swing, model.joint(f"{side}_hip_pitch_joint").id - 1])
        torso = model.body("torso_link").id - 1
        forward = Rotation.from_quat(motion["body_quat_w"][swing, torso],
                                     scalar_first=True).apply([1, 0, 0])
        pitch = np.rad2deg(np.arctan2(-forward[:, 2], np.linalg.norm(forward[:, :2], axis=1)))
        # Use the HRL foot site as the runtime point, preserving the selected swing.
        ankle = model.body(f"{side}_ankle_roll_link").id - 1
        rotation = Rotation.from_quat(motion["body_quat_w"][swing, ankle], scalar_first=True)
        site = motion["body_pos_w"][swing, ankle] + rotation.apply(model.site(f"{side}_foot").pos)
        level = np.clip(np.floor((site[:, 0] - stair["first"]) / stair["tread"]) + 1, 0, stair["count"])
        phase = np.linspace(0, 1, 101)
        source_phase = np.linspace(0, 1, len(knee))
        curves.append(np.stack([np.interp(phase, source_phase, trace) for trace in
                                (np.deg2rad(knee), np.deg2rad(hip),
                                 (site[:, 2] - level * stair["height"]) / stair["height"])], axis=-1))
        heights.append(stair["height"])
        rows.append(dict(clip=Path(metadata["file"]).name, side=side,
                         takeoff_s=takeoff / 50, landing_s=landing / 50,
                         knee_min_deg=round(knee.min().item(), 2),
                         knee_max_deg=round(knee.max().item(), 2),
                         hip_min_deg=round(hip.min().item(), 2),
                         hip_max_deg=round(hip.max().item(), 2),
                         swing_max_m=round(clearance[swing].max().item(), 3),
                         torso_mean_deg=round(pitch.mean().item(), 2)))

if "--curve" in sys.argv:
    reference = {"columns": ["knee_rad", "hip_flexion_rad", "height_over_step"],
                 "reference_step_heights_m": heights, "torso_pitch_deg": 8.63,
                 "samples": np.median(curves, axis=0).tolist()}
    Path(__file__).with_name("t2_stair_reference.json").write_text(json.dumps(reference, indent=2) + "\n")
    sys.exit(0)

with Path(__file__).with_name("stair_reference.csv").open("w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0])
    writer.writeheader()
    writer.writerows(rows)
