# 초기 ROS 2 / Gazebo 실험 코드

| 파일 | 역할 |
|---|---|
| [launch/h1_gazebo_sim.launch.py.txt](launch/h1_gazebo_sim.launch.py.txt) | 초기 Gazebo 실행 구성 보존본 (당시 들여쓰기 오류 포함) |
| [launch/h1_gazebo_sim_fixed.launch.py](launch/h1_gazebo_sim_fixed.launch.py) | 수정된 Gazebo 실행 구성 |
| [gymnasium/h1_rl_env.py](gymnasium/h1_rl_env.py) | ROS 2 관절 상태·IMU 수신, 위치 명령, Gymnasium 환경 |
| [gymnasium/h1_rl_env_quiet_v2.py](gymnasium/h1_rl_env_quiet_v2.py) | 행동 변화·자세 안정 관련 수정 실험 |

당시 파일의 보존 사본입니다. 초기 Gymnasium 환경은 하체·허리 중심 13관절 실험 단계로, 후반 27관절 MuJoCo 정책과 다릅니다. 필요한 ROS 패키지·월드 파일 전체는 포함하지 않습니다. 원래 모델과 패키지는 [ros2_heinz](https://github.com/K-d4wg/ros2_heinz)를 참고하세요.

- [ROS 2 연동 설명](../../docs/ros2_integration/README.md)
- [초기 PPO 실험 보고서](../../results/gazebo_ppo/README.md)
