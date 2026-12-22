# ROS 2·강화학습 기반 Unitree H1/H1_2 휴머노이드 보행

**채성주 | 원광대학교 전자융합공학과 | 개인 프로젝트 (2026.09.15–12.01)**

ROS 2 관절·보행 제어와 카메라 기반 목표 접근을 구현하고, 강화학습 보상 설계와 경사·계단 보행 평가를 진행했습니다. Unitree 공개 모델과 사전학습 정책을 활용한 시뮬레이션 프로젝트입니다.

[프로젝트 및 시연 영상](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/) · [ROS 2 연동](docs/ros2_integration/README.md) · [실험 결과](results/README.md) · [코드 목록](code/README.md) · [개발 과정](docs/project_timeline.md)

## 주요 결과

| 개발 단계 | 결과 | 자료 |
|---|---|---|
| Gazebo 관절 제어 | 위치 명령 0.8rad → 상태값 0.7696rad (단일 확인 사례) | [ROS 2 코드](code/ros2_gazebo/) |
| ROS 2 속도 명령 | 전진 1.653m, 회전 101.0°, 옆걸음 0.893m (각 4초, 16초 연속 시험 중 낙상 없음) | [시험 보고서](results/ros2_cmd_vel/ROS2_SCRIPTED_RESULTS.md) |
| 카메라 기반 목표 접근 | 4.5m → 1.18m 접근 후 정지 (단일 시연, 24.4초) | [연동 구성](docs/ros2_integration/README.md#4-가상-카메라와-gemini-robotics-er-연동) |
| 강화학습 진척 보상 | 대조군 대비 평균 지형 통과 수 9.9→15.2회 (체크포인트 10쌍, 각 20회) | [보상 코드](code/rewards/) · [학습 설정](configs/) |
| 모방학습 | 평지 동작 및 20.4cm 계단 4단 추종 시험 | [모방학습](results/imitation_learning/) |
| 순환 코스 | seed 43 정책(T4), 52m 쉬움·기본 코스 각 5회 모두 완주, 도전 코스 0/5 | [코스 코드](code/course/) · [평가 기록](results/circular_course/) |

카메라 목표 접근에는 공식 평지 정책을 사용했습니다. 지형 적응 강화학습 및 계단 모방학습은 별도의 실험이며, 최종 순환 코스 평가 결과와 구분합니다.

## 저장소 구성

| 경로 | 내용 |
|---|---|
| [docs/](docs/) | 개발 과정, ROS 2 제어 및 환경 이전 |
| [code/ros2_gazebo/](code/ros2_gazebo/) | 초기 ROS 2 launch 및 Gymnasium 환경 |
| [code/rewards/](code/rewards/) | 전진 진척 보상 계산과 단위 테스트 |
| [code/evaluation/](code/evaluation/) | 반복 평가, 검증 및 영상 렌더링 |
| [code/course/](code/course/) | 순환 코스 생성, 지형 판별 및 경로 추종 |
| [code/imitation_learning/](code/imitation_learning/) | 사람 계단 동작 분석 |
| [code/training_ops/](code/training_ops/) | 학습 실행, 감시 및 GPU 점검 |
| [configs/](configs/) | 공식 재현·대조군·진척 보상 설정과 파라미터 비교 |
| [results/](results/) | 시험 보고서, 평가 CSV·JSON·JSONL 및 실험 설정 |

## 수행 범위

프로젝트 목표를 정하고 시스템 연동 방향, 보상 설계, 실험 조건과 평가 기준을 결정했습니다. 실험 결과를 비교해 다음 학습 및 검증 방향을 선정했으며, 코드 작성·수정과 반복 실행에는 AI 코딩 도구(Codex CLI 등)를 활용했습니다.

이 저장소는 개발 과정에서 사용한 코드 일부와 실험 기록을 제공합니다. 전체 ROS 2 작업공간, 공식 프레임워크 및 정책 가중치는 포함하지 않습니다. 자료별 상세 내용은 각 폴더의 README를 참고해주세요.

## 관련 오픈소스 및 데이터

- [ros2_heinz](https://github.com/K-d4wg/ros2_heinz): 초기 ROS 2/Gazebo 모델 및 패키지
- [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym): 공식 평지 보행 예제와 사전학습 정책
- [unitree_rl_mjlab](https://github.com/unitreerobotics/unitree_rl_mjlab): 지형 보행 강화학습 환경
- AMASS(KIT/EKUT), SMPL-X, GMR: 모방 동작 변환·분석 (원본 데이터 미포함)
