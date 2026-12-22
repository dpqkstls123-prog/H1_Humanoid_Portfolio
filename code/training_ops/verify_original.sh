#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
if [[ -n "${ROS_DISTRO:-}${AMENT_PREFIX_PATH:-}${COLCON_PREFIX_PATH:-}" || "${PYTHONPATH:-}" == *"/opt/ros/"* ]]; then
  echo "ROS를 source하지 않은 새 터미널에서 다시 실행하세요." >&2
  exit 1
fi
unset PYTHONPATH
export WANDB_MODE=disabled PYTHONNOUSERSITE=1
if [[ ! -x .venv/bin/python ]]; then
  echo "먼저 SETUP.md에 따라 Python 3.11 가상환경을 설치하세요." >&2
  exit 1
fi
exec .venv/bin/python -I -B unitree_rl_mjlab/migration/verify.py
