# ROS 2·강화학습 기반 Unitree H1/H1_2 휴머노이드 보행

**채성주 | 원광대학교 전자융합공학과 | 개인 프로젝트 (2026.09.15–12.01)**

가상 환경에서 로봇 관절을 제어하는 단계부터 시작하여, ROS 2 속도 명령과 카메라 기반 목표 탐색을 연동하고 다양한 지형에서의 보행을 검증했습니다. Unitree 공개 모델·정책을 활용했으며 기구를 직접 설계하거나 실물 휴머노이드를 구동한 프로젝트는 아닙니다.

[시연 영상 및 실험 결과](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/) · [ROS 2 환경 및 제어 연동](docs/ros2_integration/README.md) · [강화학습 실험·평가 코드](code/README.md)

## 개발 과정

| 단계 | 구현 및 검증 |
|---|---|
| ROS 2 및 Gazebo 환경 | WSL2(Ubuntu 24.04), ROS 2 Jazzy, Gazebo Harmonic, 노드 간 토픽 통신 및 H1 관절 제어 |
| 보행 제어 연동 | 공식 H1_2 평지 보행 정책을 MuJoCo에서 실행하고 ROS 2 `/cmd_vel`로 전진·회전·옆걸음 명령 검증 |
| 카메라 기반 목표 접근 | 가상 카메라 영상, Gemini Robotics-ER, 지면 투영 및 속도 명령 연동. 1회 시연에서 4.5m → 1.18m 접근·정지, 낙상 0회 |
| 지형 보행 개선 | 공식 지형 학습 환경 적용, 진척 보상 설계, 대조군 비교, 별도 계단 모방학습 및 지형별 보상 시험 |
| 순환 코스 | seed 43 정책이 52m 쉬움·기본 코스에서 각각 5/5 완주. 도전 코스 10cm 계단은 0/5 |

## 저장소 구성

| 경로 | 내용 |
|---|---|
| [`docs/ros2_integration/`](docs/ros2_integration/) | ROS 2 개발 환경, 토픽·서비스 기반 관절 제어, 속도 명령 시험 및 카메라 연동의 구현 구조와 당시 평가 결과 |
| [`code/rewards/`](code/rewards/) | 진척 보상 계산 및 테스트 |
| [`code/evaluation/`](code/evaluation/) | 반복 평가, 정책 비교 및 환경 검증 |
| [`code/course/`](code/course/) | 52m 순환 코스와 지형 정보·속도 명령 |
| [`code/imitation_learning/`](code/imitation_learning/) | 사람 계단 동작 기준 곡선 분석 (별도 모방학습 및 후속 결합 시도 관련) |
| [`code/training_ops/`](code/training_ops/) | 학습 실행, 감시 및 설정 관리 |
| [`humanoid/`](humanoid/) | 휴머노이드 영상 포트폴리오 페이지 |
| `p/`, `v/` | 영상 미리보기와 시연 영상 (기존 공개 링크 유지) |

기존 포트폴리오 링크의 호환성을 위해 다른 프로젝트의 과거 페이지 경로(`arm/`, `track/`, `portfolio/`)도 유지합니다. 개별 로봇팔 프로젝트는 [별도 저장소](https://github.com/dpqkstls123-prog/AI_RobotArm_Portfolio)에서 확인할 수 있습니다.

## 수행 범위

프로젝트 목표, 시스템 연동 방향, 보상 설계, 실험 조건과 평가 기준을 정하고 실행 결과를 검증했습니다. 코드 작성·수정과 반복 실행에는 Codex CLI 등 AI 코딩 도구를 활용했습니다. ROS 2 관련 원본 작업공간과 실행 로그는 보존되어 있지 않아, 당시 발표자료에 기록된 구성·명령·측정 결과를 문서로 정리했습니다. `code/`에는 보존된 추가 실험 코드만 포함되어 있으며 전체 실행 환경은 아닙니다.

## 관련 오픈소스

- [ros2_heinz](https://github.com/K-d4wg/ros2_heinz): 초기 ROS 2/Gazebo 모델과 실행 패키지
- [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym): H1_2 공식 평지 보행 예제와 사전학습 정책
- [unitree_rl_mjlab](https://github.com/unitreerobotics/unitree_rl_mjlab): 후반 지형 강화학습 환경

