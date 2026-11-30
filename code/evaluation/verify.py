"""Run the school PC acceptance checks and report every outcome."""
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime

root = Path(__file__).resolve().parents[2]
code = Path(__file__).resolve().parent
py = [sys.executable, "-B"]
smi = shutil.which("nvidia-smi") or "/usr/lib/wsl/lib/nvidia-smi"
report = root / "VERIFY_RESULT.md"
lines = ["# 학교 컴퓨터 확인 결과", "", datetime.now().astimezone().isoformat(), ""]
failed = False

def record(title, status, details=""):
    global failed
    failed |= status == "실패"
    lines.extend([f"## {title} · {status}", "", details, ""])
    temp = report.with_suffix(".tmp")
    temp.write_text("\n".join(lines), encoding="utf-8")
    temp.replace(report)
    print(title, status, flush=True)

def check(title, cmd):
    try:
        result = subprocess.run(cmd, cwd=root, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True)
        record(title, "통과" if result.returncode == 0 else "실패",
               "\n".join("    " + line for line in result.stdout[-6000:].splitlines()))
        return result.returncode == 0
    except OSError as error:
        record(title, "실패", str(error))
        return False

check("GPU 인식", [smi])
gpu_ok = check("PyTorch CUDA 12.8 및 MuJoCo Warp GPU 계산", [*py, code / "gpu_smoke.py"])
hash_ok = check("체크포인트 SHA256", ["sha256sum", "--check", "SHA256SUMS"])
check("진척 보상 단위 테스트", [*py, code / "progress_reward.py"])

with tempfile.TemporaryDirectory(prefix=".verify-", dir=root) as work:
    work = Path(work)
    ref = json.loads((root / "home_reference.json").read_text())
    if hash_ok and check("평지와 12° 경사 각 1회", [
        *py, code / "evaluate.py", root / ref["checkpoint"], work / "eval",
        "--seeds", "12345", "--conditions", "flat", "slope12",
    ]):
        for terrain, expected in ref["results"].items():
            actual = json.loads((work / "eval" / "trials" / "37000" / terrain / "12345" / "result.json").read_text())
            matched = all(
                math.isclose(actual[key], value, rel_tol=0, abs_tol=ref["absolute_tolerance"])
                if type(value) is float and isinstance(actual[key], (int, float))
                else actual[key] == value
                for key, value in expected.items()
            )
            record(f"{terrain} 집 기준 비교", "통과" if matched else "실패",
                   "\n".join(f"- {k} · 집 {v} / 학교 {actual[k]}" for k, v in expected.items()))
    else:
        record("집 기준 비교", "건너뜀", "체크포인트 해시 또는 평가 실행을 확인하세요.")

    for n in (1024, 1536, 2048):
        if not gpu_ok:
            record(f"{n}개 환경", "건너뜀", "GPU 계산 확인이 실패했습니다.")
            continue
        dest = work / str(n)
        peak = None
        log = work / f"{n}.log"
        with log.open("w") as stream:
            cmd = [*py, code / "train_worker.py", "bench", "progress", str(n), dest]
            with subprocess.Popen(cmd, stdout=stream, stderr=subprocess.STDOUT) as child:
                while child.poll() is None:
                    try:
                        raw = subprocess.check_output(
                            [smi, "-i", "0", "--query-gpu=memory.used",
                             "--format=csv,noheader,nounits"], text=True,
                            stderr=subprocess.DEVNULL, timeout=5)
                        peak = max(peak or 0, int(raw.strip()))
                    except (OSError, ValueError, subprocess.SubprocessError):
                        pass
                    try:
                        child.wait(timeout=.2)
                    except subprocess.TimeoutExpired:
                        pass
        timing = dest / "benchmark.json"
        memory = f"{peak} MiB" if peak is not None else "측정 불가"
        if child.returncode == 0 and timing.exists():
            row = json.loads(timing.read_text())
            ok = row["iterations"] == 20 and peak is not None
            record(f"{n}개 환경", "통과" if ok else "실패",
                   f"{row['iterations']}회, 초기 2회 제외 {row['samples_s']:.1f} samples/s, "
                   f"{row['iteration_s']:.4f} s/회, 전체 GPU 사용량 표본 최대 {memory}.")
        else:
            with log.open("rb") as stream:
                stream.seek(max(0, log.stat().st_size - 12000))
                tail = stream.read().decode(errors="replace")
            oom = re.search(r"out of memory|CUDA_ERROR_OUT_OF_MEMORY|failed to allocate|memory allocation", tail, re.I)
            reason = "GPU 메모리 부족" if oom else f"실행 실패 (종료 코드 {child.returncode})"
            record(f"{n}개 환경", "실패", f"{reason}, GPU 표본 최대 {memory}.\n\n" +
                   "\n".join("    " + line for line in tail[-2200:].splitlines()))
sys.exit(int(failed))
