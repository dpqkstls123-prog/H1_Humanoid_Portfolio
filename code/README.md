# H1/H1_2 휴머노이드: 강화학습 실험·평가 코드

ROS 2·Gazebo 초기 실험과 Unitree H1_2(27관절) 지형 보행 학습에서 보존된 프로젝트 코드 일부를 역할별로 정리했습니다. 공식 모델 및 학습 프레임워크 전체는 포함하지 않습니다.

- 학습 프레임워크: [unitree_rl_mjlab](https://github.com/unitreerobotics/unitree_rl_mjlab) (mjlab · MuJoCo Warp · rsl_rl PPO)
- 후반 학습·평가 코드 일부는 위 저장소의 `migration/` 폴더에 모아 두고 실행했습니다(여기서는 역할별로 나눠 정리). 단독으로는 실행되지 않습니다. `course/course.py`만 표준 라이브러리로 바로 실행됩니다.
- 코드 작성·수정에는 AI 코딩 에이전트(Codex CLI 등)를 활용하고, **보상 설계 · 평가 기준 · 실험 순서 · 결과 판단은 직접** 했습니다. 각 파일이 어떤 판단에서 나왔는지 아래에 적었습니다.

ROS 2 개발 환경과 관절·보행 명령 연동 과정은 [ROS 2 제어 연동 문서](../docs/ros2_integration/README.md)에서 확인할 수 있습니다. 초기 ROS 2/Gazebo launch 및 Gymnasium 환경 소스는 [ros2_gazebo/](ros2_gazebo/)에, 보존된 시험 보고서는 [results/](../results/)에 정리했습니다.

## 추가 복구 코드

| 경로 | 내용 |
|---|---|
| [ros2_gazebo/](ros2_gazebo/) | 초기 ROS 2 launch 2종 및 Gymnasium 환경 코드 2종 |
| [evaluation/render.py](evaluation/render.py) | 저장한 평가 상태의 영상 렌더링 |
| [training_ops/gpu_smoke.py](training_ops/gpu_smoke.py) | 당시 GPU 환경 점검 |
| [course/scenes/](course/scenes/) | 52 m 순환 코스 MJCF 3종 |

## 파일과 포트폴리오 대응

페이지 번호는 기존 12페이지 PDF 및 ROS 2 보강 14페이지 PDF를 각각 표시합니다. 코드를 직접 수록하지 않은 경우에도 관련 실험을 표시했습니다.

| 폴더 | 파일 | 무엇을 하나 | 관련 포트폴리오 페이지 (기존 12p / 보강 14p) |
|---|---|---|---|
| `rewards/` | `progress_reward.py` | **전진 진척 보상.** 명령 방향으로 실제 간 속도 ÷ 명령 속도(−1 ~ 1). 몸통 기준이 아니라 세계 좌표 기준으로 계산해, 몸이 90° 돌아간 채 뒤로 걸어도 점수를 받던 좌표계 오류를 막습니다. 파일 아래에 10가지 경우의 단위 테스트가 있습니다. | 6–8 / 8–10페이지 (속도 계산 수정·진척 보상·비교 검증) |
| `evaluation/` | `robust_eval_core.py`, `evaluate.py` | **정책 평가.** 무작위 출발 조건 5개(위치 ±0.1m · 방향 ±5° · 관절 ±0.02rad) × 시험 4개(평지 · 8° · 12° 경사 · 5cm 계단) = 20회. 마지막 저장 시점 대신 이 점수로 정책을 골랐습니다. | 6·8 / 8·10페이지 (평가 조건·반복 시험) |
| | `verify.py` | 학교 PC로 옮긴 뒤 GPU · 환경 · 평가 결과가 집 PC와 같은지 점검하고 보고서로 남김 | 별도 검증 코드 (PDF 미수록) |
| `course/` | `course.py` | **52m 순환 코스.** 13m × 13m 사각형에 경사 · 계단 변을 둔 MuJoCo 지형 생성, 지형 종류 판별(지형별 보상용), 중심선을 따라가는 속도 명령(1m 앞 점 추종, 모서리 감속). | 10–11 / 12–13페이지 (순환 코스 구성·완주 결과) |
| `imitation_learning/` | `analyze_stair_reference.py` | 사람 계단 동작(AMASS · KIT)에서 한 걸음을 잘라 무릎 · 고관절 · 상체 · 발 높이 기준 곡선을 만드는 분석 | 9 / 11페이지 (별도 계단 모방 학습 관련) |
| `training_ops/` | `train_worker.py`, `monitor.py`, `training_config.py` | **무인 학습 운영.** 정해진 횟수까지 학습하고, 멈추면 마지막 체크포인트에서 이어서 돌리며, 디스크 공간과 설정 스냅샷을 관리합니다. `training_config.py`에서 진척 보상(가중치 0.5)을 공식 보상 16개에 더합니다. | 7–8 / 9–10페이지 (보상 설정·추가 학습), 운영 자동화는 PDF 미수록 |

## 실험 환경 및 설정

[공식·대조군·진척 보상 설정 3종](../configs/README.md)은 당시 이전 꾸러미에서 복구한 실제 `config_snapshot.json`입니다. [파라미터 비교표](../configs/params.csv), [참조 평가값](../results/environment_migration/home_reference.json) 및 [환경 이전 기록](../docs/environment_migration/README.md)을 함께 확인할 수 있습니다.

## 주요 결과

| 항목 | 결과 |
|---|---|
| 진척 보상 vs 대조군 (같은 학습 횟수 10쌍) | 평균 통과 9.9 → 15.2회 (20회 중), 10쌍 중 7쌍 우세 |
| 12° 경사 · 평지 속도 | 10/10 통과 · 0.52m/s (목표 0.5) |
| 52m 순환 코스 (지형별 보상, seed 43) | 쉬움 · 기본 코스 10번 모두 완주 |
| 한계 | 같은 설정도 seed에 따라 2/5 ~ 5/5, 10cm 계단은 미완 |

## 포함하지 않은 것

- 학습된 정책(체크포인트) 전체와 학습 환경 전체는 이 폴더에 포함하지 않으며, 보존된 수치 로그는 [results/](../results/)에, 시연 영상은 [영상 모음 페이지](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/)에 있습니다.
- AMASS 모션 데이터: 라이선스상 재배포할 수 없어 넣지 않았습니다.
- 13·14주차 일부 지형별 보상 구현의 전체 소스는 포함하지 않으며, 실제 확인된 설정과 평가 기록은 [results/circular_course/](../results/circular_course/)에서 확인할 수 있습니다.
