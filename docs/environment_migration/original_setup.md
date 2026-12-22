# 학교 컴퓨터 설치

## 1. Windows와 WSL에서 GPU 확인

Windows PowerShell에서 Ubuntu의 VERSION이 2인지 확인합니다.

```powershell
wsl --list --verbose
```

새 Ubuntu 터미널을 열고 다음을 실행합니다. 이 터미널에서 ROS의 setup.bash를 source하지 마세요. 빈 줄이 나오면 아래 변수는 설정되어 있지 않은 상태입니다. 셸 시작 파일이 자동으로 ROS를 불러오면 새 터미널에서 `env -u PYTHONPATH -u ROS_DISTRO -u AMENT_PREFIX_PATH -u COLCON_PREFIX_PATH /bin/bash --noprofile --norc`로 깨끗한 셸을 시작하세요.

```bash
printenv ROS_DISTRO AMENT_PREFIX_PATH COLCON_PREFIX_PATH PYTHONPATH
nvidia-smi
```

명령을 찾지 못하면 `/usr/lib/wsl/lib/nvidia-smi`를 실행하세요. RTX 5060 Ti, Driver Version, CUDA Version을 확인합니다. CUDA Version은 드라이버가 지원하는 버전이며 12.8 이상이 필요합니다. 실제 PyTorch 빌드 버전은 아래 GPU 계산으로 확인합니다.

GPU가 보이지 않거나 CUDA가 12.8 미만이면 Windows에서 NVIDIA 드라이버 페이지를 열고 **GeForce RTX 5060 Ti**, 사용 중인 Windows에 맞는 최신 드라이버를 설치합니다. Windows를 다시 시작하고 WSL에서 `nvidia-smi`를 재확인하세요. 필요하면 Windows PowerShell에서 `wsl --update`를 실행하세요. WSL 안에는 리눅스용 NVIDIA 드라이버(`nvidia-driver-*`, `cuda-drivers`)를 설치하지 마세요. [NVIDIA 드라이버 다운로드](https://www.nvidia.com/drivers/) · [NVIDIA CUDA on WSL 안내](https://docs.nvidia.com/cuda/wsl-user-guide/)

## 2. WSL 홈에 꾸러미 풀기

아래 예시는 Windows D 드라이브의 h1_migration 폴더에 ZIP을 두었을 때입니다. 컴퓨터마다 ZIP 경로만 바꾸면 됩니다. 기존 설치가 있으면 새 디렉터리에 압축을 푸세요.

```bash
sudo apt update
sudo apt install -y curl git unzip ffmpeg libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri
unzip /mnt/d/h1_migration/h1_transfer.zip -d ~
cd ~/h1_transfer
sha256sum -c SHA256SUMS
```

## 3. uv로 Python 3.11 가상환경 만들기

시스템 Python 3.12와 ROS 2 Jazzy는 그대로 사용합니다. 아래 명령은 학습용 Python과 패키지를 별도 위치에 설치합니다. [uv 설치 안내](https://docs.astral.sh/uv/getting-started/installation/) · [uv Python 안내](https://docs.astral.sh/uv/guides/install-python/)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv python install 3.11.18
uv venv --python 3.11.18 .venv
uv pip sync --python .venv/bin/python requirements.txt
uv pip check --python .venv/bin/python
.venv/bin/python --version
/usr/bin/python3 --version
export WANDB_MODE=disabled
```

PyPI의 Linux x86_64 PyTorch 2.9.0과 CUDA 12.8 의존성을 버전 고정했습니다. 저장소 안의 이전용 스크립트는 원본 코드 경로를 직접 사용하므로 별도 editable 설치가 필요하지 않습니다.

## 4. GPU 계산과 전체 확인

```bash
.venv/bin/python -B unitree_rl_mjlab/migration/gpu_smoke.py
bash verify.sh
```

첫 명령은 PyTorch에서 CUDA 행렬 곱을 실행하고 MuJoCo Warp에서 GPU로 물리 한 스텝을 진행합니다. 두 번째 명령은 체크포인트와 단위 테스트, 집 결과 비교, 환경 수별 20회 학습 속도 측정을 실행합니다. 결과는 VERIFY_RESULT.md에 기록합니다. 학교에서 전체 확인 명령을 실행할 때 학습 속도 측정과 새 평가가 시작됩니다.

## 5. 문제가 생겼을 때

- 절전으로 작업이 끊겼다면 Windows 설정 → 시스템 → 전원(및 배터리)에서 전원 연결 중 절전 시간을 **안 함**으로 바꿉니다. 학교 컴퓨터 정책으로 잠겨 있으면 관리자에게 요청하세요.
- 여유 공간은 Windows PowerShell에서 `Get-PSDrive C`, WSL에서 `df -h /mnt/c .`로 확인합니다. Windows의 실제 C 드라이브 여유와 Ubuntu 파일시스템 여유를 둘 다 확인하세요. WSL 가상 디스크는 Ubuntu에서 파일을 지워도 자동으로 줄어들지 않습니다.
- wandb 0.31.0은 RSL-RL 5.0.1의 `wandb.Settings(start_method="thread")` 호출에서 ValidationError를 냈습니다. 이 꾸러미의 고정 버전인 wandb 0.28.2로 다시 맞추세요. 이 버전이 선언한 sentry-sdk 의존성은 학교 설치용 목록에 추가했습니다. WANDB_MODE=disabled로 실행하면 로그인 없이 쓸 수 있습니다.

```bash
uv pip sync --python .venv/bin/python requirements.txt
.venv/bin/python -c 'import wandb; print(wandb.__version__)'
export WANDB_MODE=disabled
```
