# 학습 실행 및 환경 점검

장시간 학습 중 체크포인트를 관리하고 중단된 학습을 이어서 실행할 수 있도록 구성한 코드입니다. 공식 학습 설정과 대조군·진척 보상의 설정을 분리하고 실행 결과를 기록합니다.

| 파일 | 역할 |
|---|---|
| [training_config.py](training_config.py) | 병렬 환경 수, 반복 횟수와 보상 설정. 진척 보상 실험에만 `forward_progress`(가중치 0.5) 추가 |
| [train_worker.py](train_worker.py) | 설정 저장, 학습 실행 및 벤치마크. 반복 시간·보상·낙상률·지형 난이도를 기록 |
| [monitor.py](monitor.py) | 학습 프로세스 감시, 체크포인트 관리 및 중단 후 재개 |
| [gpu_smoke.py](gpu_smoke.py) | PyTorch CUDA 연산과 MuJoCo Warp GPU 구동 확인 |
| [verify_original.sh](verify_original.sh) | 다른 컴퓨터로 학습 환경을 이전할 때 사용한 검증 실행 스크립트 |

`train_worker.py`의 실행 모드는 설정 저장(`snapshot`), 학습(`train`), 20회 성능 점검(`bench`)입니다. 실험 구성은 `official`, `control`, `progress`이며, 기존 체크포인트에서 재개할 경우 `--resume`을 사용합니다.

공식 mjlab 프레임워크와 당시 작업 폴더 구조를 전제로 하는 코드입니다. 전체 환경이 포함되어 있지 않아 현재 저장소에서 그대로 실행되지는 않습니다.

- [실행 당시 학습 설정](../../configs/README.md)
- [환경 이전 검증 자료](../../results/environment_migration/README.md)
- [진척 보상 계산](../rewards/README.md)
