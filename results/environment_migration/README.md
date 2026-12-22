# 실행 환경 이전 검증 자료

ROS 2 초기 개발 환경과는 별개인 후반 MuJoCo Warp·mjlab 학습 환경을 이전할 때 보존된 실제 비교 기준값입니다.

[home_reference.json](home_reference.json)에 기록된 참조 조건은 진척 보상 `model_37000.pt`, seed 12345, 절대 허용 오차 1e-6입니다.

| 조건 | 기존 측정값 | 비고 |
|---|---:|---|
| 평지 | 0.5200348742 m/s | 10초, 낙상 없음 |
| 12° 경사 | 4.8252558863 m | 평지 3m 진입 후 경사면 순전진, 30초, 낙상 없음 |

이는 이전 전 참조값이며, 이전 후의 별도 `VERIFY_RESULT.md`가 이 폴더에 존재한다는 뜻은 아닙니다. [검증 코드](../../code/evaluation/verify.py)와 [GPU 점검 코드](../../code/training_ops/gpu_smoke.py), [실험 설정](../../configs/README.md)으로 비교 방법을 확인할 수 있습니다.

[체크포인트 SHA-256 목록](checkpoint_sha256.txt)은 보존 꾸러미에 포함된 3개 모델 파일의 당시 해시입니다. 모델 바이너리 자체는 공개 저장소에 포함하지 않았습니다.
