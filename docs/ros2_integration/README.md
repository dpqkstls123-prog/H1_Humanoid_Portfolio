# ROS 2 기반 휴머노이드 제어 및 시스템 연동

이 문서는 당시 발표자료와 보존된 원본 코드·실험 보고서를 바탕으로 정리했습니다. [Gazebo launch 및 Gymnasium 환경 코드](../../code/ros2_gazebo/)와 [속도 명령 시험 보고서](../../results/ros2_cmd_vel/ROS2_SCRIPTED_RESULTS.md)를 별도로 제공합니다. 전체 ROS 2 작업공간을 제공하는 설치 가이드는 아니며, 결과는 모두 시뮬레이션에서 얻었습니다.

[전체 프로젝트 README](../../README.md) · [시연 영상](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/#integration)

## 1. 개발 환경 및 토픽 통신

Windows 11에서 WSL2(Ubuntu 24.04 LTS)를 구성하고 ROS 2 Jazzy와 Gazebo Harmonic을 설치했습니다. `demo_nodes_cpp talker`(Publisher)와 `demo_nodes_py listener`(Subscriber)를 실행해 `/chatter` 토픽의 메시지가 동일한 순서로 전달되는 것을 확인했습니다.

```bash
source /opt/ros/jazzy/setup.bash
# 각 터미널에서 실행
ros2 run demo_nodes_cpp talker
ros2 run demo_nodes_py listener
```

이후 [ros2_heinz](https://github.com/K-d4wg/ros2_heinz)의 H1 시뮬레이션 패키지를 ROS 2 작업공간에 적용하고, `rosdep`으로 의존성을 설치한 뒤 `colcon build --symlink-install`로 빌드했습니다.

## 2. Gazebo 관절 위치 제어와 상태 피드백

```mermaid
flowchart LR
  A["ROS 2 위치 명령<br/>std_msgs/msg/Float64"] --> B["ros_gz_bridge"]
  B --> C["Gazebo 관절 위치 제어기"]
  C --> D["H1 관절 동작"]
  D --> E["/joint_states 상태 확인"]
```

| 확인 항목 | 당시 시험 |
|---|---|
| 위치 명령 토픽 | `/h1/left_shoulder_pitch_joint/cmd_pos` |
| 메시지 | `std_msgs/msg/Float64` |
| 명령 / 측정 | 0.8rad / 0.7696rad (상태값 확인 사례) |
| 시뮬레이터 제어 | Gazebo world reset 요청 및 정상 응답 확인 |
| 학습 환경 | 관절 상태와 IMU를 관측값으로 수신하고 Action → State → Reset 반복 구조 확인 |

당시 기록에 남은 관절 제어 명령:

```bash
ros2 topic pub --once /h1/left_shoulder_pitch_joint/cmd_pos \
  std_msgs/msg/Float64 "{data: 0.8}"
```

0.7696rad는 해당 시험 화면의 상태 읽기 값이며, 반복 시험으로 얻은 제어 정밀도나 오차 사양은 아닙니다. [Gazebo 관절 제어 영상](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/#s6)

## 3. MuJoCo 전환과 ROS 2 속도 명령

자체 PPO 초기 실험은 안정적인 교대 보행을 확보하지 못했습니다. [Unitree 공식 unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym)의 H1_2 사전학습 보행 정책을 재학습 없이 검증했습니다. MuJoCo에서는 20초 동안 8.89m 이동하고 낙상하지 않았지만, 동일 정책의 Gazebo 이식에서는 5.85초에 낙상했습니다. 물리 모델·토크 한계·제어 시점 등의 원인 후보를 분리하지 못해 MuJoCo를 주 실행 환경으로 선택했습니다.

```mermaid
flowchart LR
  A["ROS 2 /cmd_vel<br/>전진·횡이동·회전"] --> B["공식 H1_2 보행 정책<br/>47차원 관측, 50Hz"]
  B --> C["다리 12관절 목표"]
  C --> D["PD 제어 500Hz"]
  D --> E["MuJoCo"]
  E --> B
```

정책은 공식 평지 보행 예제를 재사용했습니다. 초기 47차원/12관절 정책과 후반 지형 학습용 27관절 환경은 별도 단계입니다.

### 속도 명령 시험 (각 명령 4초)

| 명령 | 목표 속도 | 목표 이동량 | 측정 이동량 |
|---|---:|---:|---:|
| 전진 | 0.5m/s | 2.0m | 1.65m |
| 제자리 회전 | 0.5rad/s | 114.6° | 101.0° |
| 옆걸음 | 0.3m/s | 1.2m | 0.89m |

전진·회전·옆걸음 방향에 맞춰 동작했으며 해당 시퀀스에서 낙상 0회였습니다. 당시 16초 구간별 명령 적용률·정지 잔류 변위·발 교대 횟수는 [실험 보고서](../../results/ros2_cmd_vel/ROS2_SCRIPTED_RESULTS.md)에 기록되어 있습니다. 목표 이동량과의 차이는 가속·정지 구간 등을 포함한 당시 측정값으로 남겼습니다. 제어 정밀도나 반복 성공률로 해석하지 않습니다.

## 4. 가상 카메라와 Gemini Robotics-ER 연동

- 머리 위치의 가상 카메라 컬러 영상(640×480, 5Hz)을 ROS 2로 발행했습니다. 카메라 정보와 자세도 활용했습니다.
- Gemini Robotics-ER은 영상에서 대상의 바닥 접점 픽셀을 판단하며, 실제 목표 좌표를 API 입력으로 제공하지 않았습니다.
- 카메라 자세를 이용해 목표 방향·거리를 지면에 투영하고, `/cmd_vel` 속도 명령을 통해 공식 보행 정책에 전달했습니다.
- 응답 지연(평균 5.3초, 5회 호출)이 있어 마지막 목표를 기준으로 명령을 갱신하고, 목표를 잃거나 오래된 정보가 되면 정지하도록 구성했습니다.

```mermaid
flowchart TD
  A["MuJoCo 가상 카메라<br/>640×480 / 5Hz"] --> B["ROS 2 영상 토픽"]
  B --> C["Gemini Robotics-ER<br/>목표 바닥 접점"]
  C --> D["지면 투영<br/>거리·방향 계산"]
  D --> E["ROS 2 /cmd_vel<br/>속도 명령 50Hz"]
  E --> F["공식 H1_2 보행 정책"]
  F --> G["MuJoCo 관절 구동"]
```

**시연 1회 결과:** 초기 거리 4.5m에서 1.18m까지 접근하여 정지했습니다(24.4초, 낙상 0회). 반복 시험에 따른 성공률은 측정하지 않았습니다. [목표 접근 영상](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/#s10)

## 5. 학습 단계와 구분해야 할 점

위 자율 접근은 공식 평지 보행 정책을 사용한 별도 ROS 2 통합 시연입니다. 이후 만든 지형 적응 정책의 52m 코스 결과와 동일한 정책이거나, 최종 지형 정책에 Gemini를 통합해 검증한 결과를 의미하지 않습니다. 최종 지형 정책 기반 Gemini 연동은 준비까지 하였으나 실제 호출 시연을 완료하지 못했습니다.

코드 작성·수정은 AI 코딩 도구를 활용했고, 프로젝트 목표와 시험 조건, 평가 기준 및 결과 해석을 직접 결정했습니다.

## 기록 근거

- 3주차: Windows 11 기반 ROS 2 개발 환경 (토픽 통신 확인)
- 4주차: H1 Gazebo 시뮬레이션 (작업공간, 브리지 및 관절 명령)
- 7주차: 강화학습 환경 구축 (관절 명령·상태, Reset 및 Gymnasium 연동)
- 10주차: 공식 보행 예제 적용과 Gemini 연동 (속도 명령 및 목표 접근)
- 14주차: 순환 코스 (최종 지형 정책의 Gemini 호출 시연 미완료)

