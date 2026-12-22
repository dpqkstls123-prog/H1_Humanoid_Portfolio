# 공식 재현·대조군·진척 보상 실험 설정

H1_2 지형 보행 학습 당시 사용한 공식 재현, 대조군, 진척 보상 설정입니다. 각 실행의 `config_snapshot.json`을 기준으로 비교했습니다.

| 설정 | 공식 재현 | 대조군 | 진척 보상 |
|---|---:|---:|---:|
| 환경 수 | 1,024 | 1,024 | 1,024 |
| 시작 체크포인트 | 처음부터 학습 (설정 파일은 10,000회 재개 시점) | model_36000.pt | model_36000.pt |
| 보상 항목 수 | 16 | 16 | 17 |
| forward_progress 가중치 | 없음 | 없음 | 0.5 |
| max_iterations 설정값 | 40,000 | 46,001 | 46,001 |

대조군과 진척 보상 실험은 같은 시작 체크포인트와 환경 수를 사용했습니다. 실험군에만 `forward_progress`(가중치 0.5)를 추가했습니다. `max_iterations`는 당시 설정값이며 모든 실험이 그 횟수까지 종료되었음을 뜻하지 않습니다.

- [공식 재현 설정](official/config_snapshot.json)
- [대조군 설정](control/config_snapshot.json)
- [진척 보상 설정](progress/config_snapshot.json)
- [항목별 비교 CSV](params.csv) / [설명 포함 비교표](PARAMS.md)
- [학습 환경 의존성](requirements.txt) (당시 Python 3.11.18, mjlab 1.2.0, MuJoCo/MuJoCo Warp 3.5.0, PyTorch 2.9.0)
- [실행 환경 이전 검증](../results/environment_migration/README.md)

원본 프레임워크는 [unitree_rl_mjlab](https://github.com/unitreerobotics/unitree_rl_mjlab)의 commit `1425b15f73bd4095f0df53709d7c389c3eb9e790`을 바탕으로 사용했습니다. 해당 오픈소스에는 [Apache-2.0 라이선스](../docs/environment_migration/UPSTREAM_LICENCE.txt)가 적용됩니다.
