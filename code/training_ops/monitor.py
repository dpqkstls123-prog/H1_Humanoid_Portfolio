"""Run a finite training session and resume from atomic checkpoints."""
import argparse
import fcntl
import json
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

parser = argparse.ArgumentParser()
parser.add_argument("variant", choices=("official", "progress", "control"))
parser.add_argument("num_envs", type=int)
parser.add_argument("target", type=int)
parser.add_argument("output", type=lambda p: Path(p).resolve())
parser.add_argument("--resume", type=lambda p: Path(p).resolve())
args = parser.parse_args()
if args.num_envs < 1 or args.target < 1:
    parser.error("num_envs and target must be positive")
root = args.output
root.mkdir(parents=True, exist_ok=True)
lock = (root / "monitor.lock").open("a")
fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
spec = dict(variant=args.variant, num_envs=args.num_envs, target=args.target,
            resume=str(args.resume) if args.resume else None)
manifest = root / "monitor_config.json"
if manifest.exists() and json.loads(manifest.read_text()) != spec:
    parser.error("Use a new output directory for different training settings")
manifest.write_text(json.dumps(spec, indent=2))
stopping = False

def request_stop(*_):
    global stopping
    stopping = True

signal.signal(signal.SIGINT, request_stop)
signal.signal(signal.SIGTERM, request_stop)

def checkpoints():
    found = []
    for path in root.glob("attempt-*/model_*.pt"):
        match = re.fullmatch(r"model_(\d+)\.pt", path.name)
        if match and path.stat().st_size:
            found.append((int(match[1]), path))
    return sorted(found)

def report(message, attempt=None):
    progress = attempt / "progress.json" if attempt else None
    detail = progress.read_text() if progress and progress.exists() else ""
    tmp = root / ".STATUS.tmp"
    tmp.write_text(f"# 학습 상태\n\n{message}\n\n{detail}\n", encoding="utf-8")
    tmp.replace(root / "STATUS.md")

def prune():
    files = checkpoints()
    for label, path in files[:-5]:
        if label % 1000:
            path.unlink()
    return files[-1] if files else (None, args.resume)

for retry in range(4):
    label, resume = prune()
    if label == args.target - 1:
        report(f"완료. 체크포인트 {resume}")
        sys.exit(0)
    if stopping:
        break
    index = max((int(p.name.split("-")[1]) for p in root.glob("attempt-[0-9]*") if p.name.split("-")[1].isdigit()), default=0) + 1
    attempt = root / f"attempt-{index:04d}"
    attempt.mkdir()
    cmd = [sys.executable, "-B", str(Path(__file__).with_name("train_worker.py")),
           "train", args.variant, str(args.num_envs), str(attempt), "--target", str(args.target)]
    if resume:
        cmd.extend(["--resume", str(resume)])
    with (attempt / "console.log").open("w") as log:
        with subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, start_new_session=True) as child:
            while child.poll() is None:
                if stopping:
                    child.terminate()
                    child.wait()
                    break
                prune()
                report(f"학습 중. 실행 {index}, PID {child.pid}", attempt)
                try:
                    child.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    pass
    if stopping or (attempt / "stopped.json").exists():
        report("안전 중단", attempt)
        sys.exit(1)
    label, final = prune()
    if child.returncode == 0 and label == args.target - 1:
        report(f"완료. 체크포인트 {final}", attempt)
        sys.exit(0)
    report(f"종료 코드 {child.returncode}. 자동 복구 시도 {retry + 1}/3", attempt)
report("중단. 콘솔 로그와 마지막 체크포인트를 확인하세요.")
sys.exit(1)
