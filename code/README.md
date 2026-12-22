# 휴머노이드 제어·학습 및 평가 코드

ROS 2/Gazebo의 초기 관절 제어 실험과 MuJoCo 기반 H1_2 지형 보행 프로젝트에서 사용한 코드입니다. 전진 진척 보상, 반복 평가, 경로 추종, 학습 운영 기능을 분류했습니다.

## 코드 구성

| 폴더 | 역할 |
|---|---|
| [ros2_gazebo/](ros2_gazebo/) | ROS 2 launch, 관절 위치 명령, 상태·센서 수신 및 초기 Gymnasium 환경 |
| [rewards/](rewards/) | 명령 방향으로의 실제 진척 계산 및 단위 테스트 |
| [evaluation/](evaluation/) | 저장된 정책의 지형별 반복 평가, 결과 기록 및 영상 렌더링 |
| [course/](course/) | 52m 순환 코스 MJCF 생성, 지형 분류, 중심선 경로 추종 명령 |
| [imitation_learning/](imitation_learning/) | 변환된 사람 계단 모션의 관절각·발 높이 분석 |
| [training_ops/](training_ops/) | 학습 설정, 실행, 체크포인트 재개, GPU 환경 점검 |

각 폴더의 README에 파일 역할과 시험 조건을 설명했습니다.

## 파일과 포트폴리오 대응

| 주요 파일 | 내용 | ROS 2 보강 포트폴리오 (14p) |
|---|---|---|
| [progress_reward.py](rewards/progress_reward.py) | 명령 방향으로 투영한 실제 속도를 이용한 보상 계산 및 10개 단위 테스트 | 8–10페이지 |
| [robust_eval_core.py](evaluation/robust_eval_core.py), [evaluate.py](evaluation/evaluate.py) | 초기 위치·방향·다리 관절각을 바꾼 반복 평가 | 8·10페이지 |
| [verify.py](evaluation/verify.py), [render.py](evaluation/render.py) | 실행 환경 비교 및 평가 궤적 영상 출력 | 별도 시험 및 운영 자료 |
| [course.py](course/course.py), [scenes/](course/scenes/) | 순환 코스 생성, 지형 종류 판별 및 경로 추종 | 12–13페이지 |
| [analyze_stair_reference.py](imitation_learning/analyze_stair_reference.py) | 사람 계단 동작의 스윙 구간 추출 및 기준 동작 분석 | 11페이지 |
| [training_config.py](training_ops/training_config.py), [train_worker.py](training_ops/train_worker.py), [monitor.py](training_ops/monitor.py) | 대조군·진척 보상 설정, 학습 실행 및 운영 | 9–10페이지 (학습 설정), 운영 코드는 별도 |

## 개발 환경

- 초기 실험: ROS 2 Jazzy, Gazebo Harmonic, Gymnasium
- 평지 보행: Unitree `unitree_rl_gym`, MuJoCo
- 지형 학습: [unitree_rl_mjlab](https://github.com/unitreerobotics/unitree_rl_mjlab), mjlab, MuJoCo Warp, rsl_rl PPO

[학습 설정](../configs/README.md) · [실험 결과](../results/README.md) · [ROS 2 연동](../docs/ros2_integration/README.md)

코드 작성과 수정에는 Codex CLI 등 AI 코딩 도구를 활용하고, 보상 설계와 평가 기준, 실험 조건, 결과 분석을 담당했습니다. 일부 코드에서는 당시 공식 프레임워크와 폴더 구조가 필요합니다. `course/course.py`는 Python 표준 라이브러리만으로 지형 파일을 생성할 수 있습니다.

## 결과 및 한계

- 진척 보상 실험: 평균 지형 통과 수 9.9→15.2회(20회 기준), 10쌍 중 7쌍에서 대조군보다 높은 통과 수 확인
- 52m 순환 코스: seed 43 정책으로 쉬움·기본 코스 각각 5/5 완주, 도전 코스 0/5
- 같은 설정의 정책도 seed에 따라 평가 결과가 달랐습니다. 추가 검증은 [실험 기록](../results/)을 참고해주세요.

공식 프레임워크 전체, 학습된 정책 가중치 및 AMASS 원본 데이터는 포함하지 않습니다. 후반 지형별 보상의 전체 구현 파일도 제공하지 않으며, 해당 시험의 설정 및 평가 자료는 [순환 코스 실험 기록](../results/circular_course/)에서 확인할 수 있습니다.
