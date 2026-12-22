# ROS 2·강화학습 기반 Unitree H1/H1_2 휴머노이드 보행

**채성주 | 원광대학교 전자융합공학과 | 개인 프로젝트 (2026.09.15–12.01)**

ROS 2 기반 관절·보행 제어부터 카메라 기반 목표 접근, 강화학습 보상 설계 및 경사·계단 순환 코스 평가까지 진행한 시뮬레이션 프로젝트입니다. 공개 모델과 사전학습 정책을 활용했으며 실물 로봇 제작·구동 프로젝트는 아닙니다.

[시연 영상](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/) · [ROS 2 연동 상세](docs/ros2_integration/README.md) · [실험 결과](results/README.md) · [코드 목록](code/README.md) · [개발 과정](docs/project_timeline.md)

## 주요 결과

| 개발 단계 | 결과와 평가 범위 | 자료 |
|---|---|---|
| Gazebo 관절 제어 | ROS 2 위치 명령 0.8 rad → 상태값 0.7696 rad (단일 확인 사례) | [초기 ROS 2 코드](code/ros2_gazebo/) |
| 공식 평지 정책 /cmd_vel | 전진 1.653 m, 회전 101.0°, 옆걸음 0.893 m (각 4초, 16초 연속 시험 중 낙상 없음) | [당시 보고서](results/ros2_cmd_vel/ROS2_SCRIPTED_RESULTS.md) |
| 카메라 기반 목표 접근 | 4.5 m → 1.18 m 접근 후 정지 (단일 시연, 24.4초) | [연동 설명](docs/ros2_integration/README.md#4-가상-카메라와-gemini-robotics-er-연동) |
| 강화학습 보상 비교 | 동일 시작 정책·1,024 환경에서 공식 보상 16개 vs 17개 (진척 보상 0.5), 후속 보상 조합 평가 | [실제 설정](configs/README.md) · [보상 실험](results/terrain_reward/) |
| 계단 모방학습 | 평지·4단 계단 별도 정책의 검증, 지형 보행 RL과 구분 | [모방학습](results/imitation_learning/) |
| 순환 코스 | 최종 발표상 seed 43 정책, 52 m 쉬움·기본 코스 각 5/5 완주 (도전 10cm 0/5) | [보존된 후속 실험 기록](results/circular_course/) |

순환 코스 발표의 최종 seed 43 성과와 백업에서 확인된 T1·T4·T5 등 개별 시험은 동일한 시험으로 간주하지 않습니다. 카메라 접근 시연은 공식 평지 정책을 대상으로 수행했으며 최종 지형 정책과의 통합 시험은 별개입니다.

## 저장소 구성

| 경로 | 내용 |
|---|---|
| [docs/](docs/) | 개발 흐름, ROS 2 시스템 구성 및 평가 방법 |
| [code/ros2_gazebo/](code/ros2_gazebo/) | 보존된 초기 ROS 2 launch 기록 및 Gymnasium 환경 코드 |
| [code/rewards/](code/rewards/) | 전진 진척 보상, 단위 테스트 |
| [code/evaluation/](code/evaluation/) | 반복 평가·검증 및 저장 상태 렌더링 |
| [code/course/](code/course/) | 순환 코스 생성 코드와 MJCF 지형 |
| [code/imitation_learning/](code/imitation_learning/) | 사람 계단 동작 기준 분석 코드 |
| [code/training_ops/](code/training_ops/) | 학습 실행, 감시, 설정 및 GPU 검증 |
| [configs/](configs/) | 공식 재현·대조군·진척 보상 실제 설정, 파라미터 비교 및 의존성 |
| [results/](results/) | 보존된 보고서, CSV·JSON·JSONL 및 실험 설정 |
| [humanoid/](humanoid/) · [p/](p/) · [v/](v/) | 영상 페이지, 미리보기 및 영상 |
| [arm/](arm/) · [track/](track/) · [portfolio/](portfolio/) | 이전 PDF·영상 링크의 호환 경로 |

## 수행 범위 및 자료 안내

프로젝트 목표, 시스템 연동 방향, 보상 설계, 실험 조건·평가 기준, 결과 판단을 직접 수행했습니다. 코드 작성·수정과 반복 실행에는 AI 코딩 도구(Codex CLI 등)를 활용했습니다.

이 저장소는 보존된 원본 코드 일부, 당시 실험 보고서·수치 자료, 발표 기록을 기반으로 한 설명 문서로 구성됩니다. ROS 2 전체 작업공간과 모든 실행 파일을 제공하는 완전한 재현 환경은 아닙니다. 실험 결과와 원본 파일의 대응은 [자료 안내](results/README.md)와 [복구 파일 목록](results/source_manifest.csv)을 참고하세요.

## 관련 오픈소스

- [ros2_heinz](https://github.com/K-d4wg/ros2_heinz): 초기 ROS 2/Gazebo 모델 및 패키지
- [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym): 공식 평지 보행 예제와 사전학습 정책
- [unitree_rl_mjlab](https://github.com/unitreerobotics/unitree_rl_mjlab): 지형 강화학습 환경
- AMASS(KIT/EKUT), SMPL-X 및 GMR: 별도 모방 동작 변환·분석에 활용 (원본 데이터는 포함하지 않음)
