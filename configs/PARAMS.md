# 발표용 파라미터

세 실행의 configs 아래 config_snapshot.json에서 뽑았습니다. 공식 원본은 같은 파일의 original, 실행값은 effective입니다. ★는 원본과 달라진 칸입니다.
지형의 num_rows는 난이도 행 수, 각 지형의 proportion은 생성 비율입니다. 명령 범위의 velocity_stages는 학습 중 범위가 넓어지는 시점을 뜻합니다.
원본 num_envs는 설정 함수의 기본값입니다. 체크포인트 파일 번호는 0부터 시작하므로 model_36000.pt의 실제 완료 횟수는 36,001회입니다.

## 보상

| 이름 | 설명 | 공식 원본 값 | 공식 재현 학습 | 진척 보상 학습 | 대조군 |
| --- | --- | --- | --- | --- | --- |
| track_linear_velocity · 가중치 | 지시한 이동 속도를 따라가면 보상합니다. | 1.0 | 1.0 | 1.0 | 1.0 |
| track_linear_velocity · 파라미터 |  | {"command_name":"twist","std":0.5} | {"command_name":"twist","std":0.5} | {"command_name":"twist","std":0.5} | {"command_name":"twist","std":0.5} |
| track_angular_velocity · 가중치 | 지시한 회전 속도를 따라가면 보상합니다. | 1.0 | 1.0 | 1.0 | 1.0 |
| track_angular_velocity · 파라미터 |  | {"command_name":"twist","std":0.7071067811865476} | {"command_name":"twist","std":0.7071067811865476} | {"command_name":"twist","std":0.7071067811865476} | {"command_name":"twist","std":0.7071067811865476} |
| body_orientation_l2 · 가중치 | 몸통이 기울어지는 정도를 줄입니다. | -1.0 | -1.0 | -1.0 | -1.0 |
| body_orientation_l2 · 파라미터 |  | {"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":["torso_link"],"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":["torso_link"],"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":["torso_link"],"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":["torso_link"],"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} |
| pose · 가중치 | 관절이 기준 자세에서 많이 벗어나지 않도록 합니다. | 1.0 | 1.0 | 1.0 | 1.0 |
| pose · 파라미터 |  | {"asset_cfg":{"name":"robot","joint_names":".*","joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false},"command_name":"twist","std_standing":{".*":0.05},"std_walking":{".*hip_yaw.*":0.15,".*hip_pitch.*":0.5,".*hip_roll.*":0.15,".*knee.*":0.5,".*ankle_pitch.*":0.15,".*ankle_roll.*":0.1,".*torso.*":0.15,".*shoulder_pitch.*":0.15,".*shoulder_roll.*":0.1,".*shoulder_yaw.*":0.1,".*elbow.*":0.1,".*wrist.*":0.1},"std_running":{".*hip_yaw.*":0.25,".*hip_pitch.*":0.5,".*hip_roll.*":0.25,".*knee.*":0.5,".*ankle_pitch.*":0.25,".*ankle_roll.*":0.1,".*torso.*":0.25,".*shoulder_pitch.*":0.25,".*shoulder_roll.*":0.1,".*shoulder_yaw.*":0.1,".*elbow.*":0.1,".*wrist.*":0.1},"walking_threshold":0.1,"running_threshold":1.5} | {"asset_cfg":{"name":"robot","joint_names":".*","joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false},"command_name":"twist","std_standing":{".*":0.05},"std_walking":{".*hip_yaw.*":0.15,".*hip_pitch.*":0.5,".*hip_roll.*":0.15,".*knee.*":0.5,".*ankle_pitch.*":0.15,".*ankle_roll.*":0.1,".*torso.*":0.15,".*shoulder_pitch.*":0.15,".*shoulder_roll.*":0.1,".*shoulder_yaw.*":0.1,".*elbow.*":0.1,".*wrist.*":0.1},"std_running":{".*hip_yaw.*":0.25,".*hip_pitch.*":0.5,".*hip_roll.*":0.25,".*knee.*":0.5,".*ankle_pitch.*":0.25,".*ankle_roll.*":0.1,".*torso.*":0.25,".*shoulder_pitch.*":0.25,".*shoulder_roll.*":0.1,".*shoulder_yaw.*":0.1,".*elbow.*":0.1,".*wrist.*":0.1},"walking_threshold":0.1,"running_threshold":1.5} | {"asset_cfg":{"name":"robot","joint_names":".*","joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false},"command_name":"twist","std_standing":{".*":0.05},"std_walking":{".*hip_yaw.*":0.15,".*hip_pitch.*":0.5,".*hip_roll.*":0.15,".*knee.*":0.5,".*ankle_pitch.*":0.15,".*ankle_roll.*":0.1,".*torso.*":0.15,".*shoulder_pitch.*":0.15,".*shoulder_roll.*":0.1,".*shoulder_yaw.*":0.1,".*elbow.*":0.1,".*wrist.*":0.1},"std_running":{".*hip_yaw.*":0.25,".*hip_pitch.*":0.5,".*hip_roll.*":0.25,".*knee.*":0.5,".*ankle_pitch.*":0.25,".*ankle_roll.*":0.1,".*torso.*":0.25,".*shoulder_pitch.*":0.25,".*shoulder_roll.*":0.1,".*shoulder_yaw.*":0.1,".*elbow.*":0.1,".*wrist.*":0.1},"walking_threshold":0.1,"running_threshold":1.5} | {"asset_cfg":{"name":"robot","joint_names":".*","joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false},"command_name":"twist","std_standing":{".*":0.05},"std_walking":{".*hip_yaw.*":0.15,".*hip_pitch.*":0.5,".*hip_roll.*":0.15,".*knee.*":0.5,".*ankle_pitch.*":0.15,".*ankle_roll.*":0.1,".*torso.*":0.15,".*shoulder_pitch.*":0.15,".*shoulder_roll.*":0.1,".*shoulder_yaw.*":0.1,".*elbow.*":0.1,".*wrist.*":0.1},"std_running":{".*hip_yaw.*":0.25,".*hip_pitch.*":0.5,".*hip_roll.*":0.25,".*knee.*":0.5,".*ankle_pitch.*":0.25,".*ankle_roll.*":0.1,".*torso.*":0.25,".*shoulder_pitch.*":0.25,".*shoulder_roll.*":0.1,".*shoulder_yaw.*":0.1,".*elbow.*":0.1,".*wrist.*":0.1},"walking_threshold":0.1,"running_threshold":1.5} |
| body_ang_vel · 가중치 | 몸통이 빠르게 흔들리거나 돌아가는 것을 줄입니다. | -0.05 | -0.05 | -0.05 | -0.05 |
| body_ang_vel · 파라미터 |  | {"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":["torso_link"],"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":["torso_link"],"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":["torso_link"],"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":["torso_link"],"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} |
| angular_momentum · 가중치 | 로봇 전체의 회전 운동량을 줄입니다. | -0.025 | -0.025 | -0.025 | -0.025 |
| angular_momentum · 파라미터 |  | {"sensor_name":"robot/root_angmom"} | {"sensor_name":"robot/root_angmom"} | {"sensor_name":"robot/root_angmom"} | {"sensor_name":"robot/root_angmom"} |
| is_terminated · 가중치 | 종료 조건을 밟으면 벌점을 줍니다. | -200.0 | -200.0 | -200.0 | -200.0 |
| is_terminated · 파라미터 |  | {} | {} | {} | {} |
| joint_acc_l2 · 가중치 | 관절 속도가 갑자기 변하면 벌점을 줍니다. | -2.5e-07 | -2.5e-07 | -2.5e-07 | -2.5e-07 |
| joint_acc_l2 · 파라미터 |  | {} | {} | {} | {} |
| joint_pos_limits · 가중치 | 관절 각도가 정해진 한계를 넘으면 벌점을 줍니다. | -10.0 | -10.0 | -10.0 | -10.0 |
| joint_pos_limits · 파라미터 |  | {} | {} | {} | {} |
| action_rate_l2 · 가중치 | 연속된 정책 출력이 크게 달라지면 벌점을 줍니다. | -0.05 | -0.05 | -0.05 | -0.05 |
| action_rate_l2 · 파라미터 |  | {} | {} | {} | {} |
| foot_gait · 가중치 | 스윙과 지지 시점이 목표 보행 위상에 맞도록 합니다. | 0.5 | 0.5 | 0.5 | 0.5 |
| foot_gait · 파라미터 |  | {"period":0.6,"offset":[0.0,0.5],"threshold":0.56,"command_threshold":0.1,"command_name":"twist","sensor_name":"feet_ground_contact"} | {"period":0.6,"offset":[0.0,0.5],"threshold":0.56,"command_threshold":0.1,"command_name":"twist","sensor_name":"feet_ground_contact"} | {"period":0.6,"offset":[0.0,0.5],"threshold":0.56,"command_threshold":0.1,"command_name":"twist","sensor_name":"feet_ground_contact"} | {"period":0.6,"offset":[0.0,0.5],"threshold":0.56,"command_threshold":0.1,"command_name":"twist","sensor_name":"feet_ground_contact"} |
| foot_clearance · 가중치 | 발을 들 때 목표 높이에 가깝게 움직이도록 합니다. | -1.0 | -1.0 | -1.0 | -1.0 |
| foot_clearance · 파라미터 |  | {"target_height":0.1,"command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":["left_foot","right_foot"],"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"target_height":0.1,"command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":["left_foot","right_foot"],"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"target_height":0.1,"command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":["left_foot","right_foot"],"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"target_height":0.1,"command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":["left_foot","right_foot"],"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} |
| foot_slip · 가중치 | 땅에 닿은 발이 미끄러지면 벌점을 줍니다. | -0.25 | -0.25 | -0.25 | -0.25 |
| foot_slip · 파라미터 |  | {"sensor_name":"feet_ground_contact","command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":["left_foot","right_foot"],"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"sensor_name":"feet_ground_contact","command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":["left_foot","right_foot"],"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"sensor_name":"feet_ground_contact","command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":["left_foot","right_foot"],"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"sensor_name":"feet_ground_contact","command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":null,"joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":["left_foot","right_foot"],"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} |
| soft_landing · 가중치 | 발이 거칠게 착지하는 것을 줄입니다. | -0.001 | -0.001 | -0.001 | -0.001 |
| soft_landing · 파라미터 |  | {"sensor_name":"feet_ground_contact","command_name":"twist","command_threshold":0.1} | {"sensor_name":"feet_ground_contact","command_name":"twist","command_threshold":0.1} | {"sensor_name":"feet_ground_contact","command_name":"twist","command_threshold":0.1} | {"sensor_name":"feet_ground_contact","command_name":"twist","command_threshold":0.1} |
| stand_still · 가중치 | 정지 명령을 받으면 관절이 움직이는 것을 줄입니다. | -1.0 | -1.0 | -1.0 | -1.0 |
| stand_still · 파라미터 |  | {"command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":".*","joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":".*","joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":".*","joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} | {"command_name":"twist","command_threshold":0.1,"asset_cfg":{"name":"robot","joint_names":".*","joint_ids":"slice(None, None, None)","body_names":null,"body_ids":"slice(None, None, None)","geom_names":null,"geom_ids":"slice(None, None, None)","site_names":null,"site_ids":"slice(None, None, None)","actuator_names":null,"actuator_ids":"slice(None, None, None)","tendon_names":null,"tendon_ids":"slice(None, None, None)","camera_names":null,"camera_ids":"slice(None, None, None)","light_names":null,"light_ids":"slice(None, None, None)","material_names":null,"material_ids":"slice(None, None, None)","preserve_order":false}} |
| self_collisions · 가중치 | 로봇 자체의 부품끼리 충돌하면 벌점을 줍니다. | -1.0 | -1.0 | -1.0 | -1.0 |
| self_collisions · 파라미터 |  | {"sensor_name":"self_collision","force_threshold":10.0} | {"sensor_name":"self_collision","force_threshold":10.0} | {"sensor_name":"self_collision","force_threshold":10.0} | {"sensor_name":"self_collision","force_threshold":10.0} |
| forward_progress · 가중치 | 명령 방향으로 실제 이동한 속도에 보상하며 역방향에는 벌점을 줍니다. | 없음 | 없음 | ★ 0.5 | 없음 |
| forward_progress · 파라미터 |  | 없음 | 없음 | ★ {"command_name":"twist"} | 없음 |

## PPO

| 이름 | 설명 | 공식 원본 값 | 공식 재현 학습 | 진척 보상 학습 | 대조군 |
| --- | --- | --- | --- | --- | --- |
| agent.algorithm.num_learning_epochs |  | 5 | 5 | 5 | 5 |
| agent.algorithm.num_mini_batches |  | 4 | 4 | 4 | 4 |
| agent.algorithm.learning_rate |  | 0.001 | 0.001 | 0.001 | 0.001 |
| agent.algorithm.schedule |  | "adaptive" | "adaptive" | "adaptive" | "adaptive" |
| agent.algorithm.gamma |  | 0.99 | 0.99 | 0.99 | 0.99 |
| agent.algorithm.lam |  | 0.95 | 0.95 | 0.95 | 0.95 |
| agent.algorithm.entropy_coef |  | 0.01 | 0.01 | 0.01 | 0.01 |
| agent.algorithm.desired_kl |  | 0.01 | 0.01 | 0.01 | 0.01 |
| agent.algorithm.max_grad_norm |  | 1.0 | 1.0 | 1.0 | 1.0 |
| agent.algorithm.value_loss_coef |  | 1.0 | 1.0 | 1.0 | 1.0 |
| agent.algorithm.use_clipped_value_loss |  | true | true | true | true |
| agent.algorithm.clip_param |  | 0.2 | 0.2 | 0.2 | 0.2 |
| agent.algorithm.normalize_advantage_per_mini_batch |  | false | false | false | false |
| agent.algorithm.optimizer |  | "adam" | "adam" | "adam" | "adam" |
| agent.algorithm.share_cnn_encoders |  | false | false | false | false |
| agent.algorithm.class_name |  | "PPO" | "PPO" | "PPO" | "PPO" |

## 신경망

| 이름 | 설명 | 공식 원본 값 | 공식 재현 학습 | 진척 보상 학습 | 대조군 |
| --- | --- | --- | --- | --- | --- |
| agent.actor.hidden_dims |  | [512,256,128] | [512,256,128] | [512,256,128] | [512,256,128] |
| agent.actor.activation |  | "elu" | "elu" | "elu" | "elu" |
| agent.actor.obs_normalization |  | true | true | true | true |
| agent.actor.cnn_cfg |  | 없음 | 없음 | 없음 | 없음 |
| agent.actor.distribution_cfg.class_name |  | "GaussianDistribution" | "GaussianDistribution" | "GaussianDistribution" | "GaussianDistribution" |
| agent.actor.distribution_cfg.init_std |  | 1.0 | 1.0 | 1.0 | 1.0 |
| agent.actor.distribution_cfg.std_type |  | "scalar" | "scalar" | "scalar" | "scalar" |
| agent.actor.class_name |  | "MLPModel" | "MLPModel" | "MLPModel" | "MLPModel" |
| agent.critic.hidden_dims |  | [512,256,128] | [512,256,128] | [512,256,128] | [512,256,128] |
| agent.critic.activation |  | "elu" | "elu" | "elu" | "elu" |
| agent.critic.obs_normalization |  | true | true | true | true |
| agent.critic.cnn_cfg |  | 없음 | 없음 | 없음 | 없음 |
| agent.critic.distribution_cfg |  | 없음 | 없음 | 없음 | 없음 |
| agent.critic.class_name |  | "MLPModel" | "MLPModel" | "MLPModel" | "MLPModel" |
| agent.obs_groups.actor |  | ["actor"] | ["actor"] | ["actor"] | ["actor"] |
| agent.obs_groups.critic |  | ["critic"] | ["critic"] | ["critic"] | ["critic"] |

## 학습

| 이름 | 설명 | 공식 원본 값 | 공식 재현 학습 | 진척 보상 학습 | 대조군 |
| --- | --- | --- | --- | --- | --- |
| agent.seed |  | 42 | 42 | 42 | 42 |
| agent.num_steps_per_env |  | 24 | 24 | 24 | 24 |
| agent.max_iterations |  | 10001 | ★ 40000 | ★ 46001 | ★ 46001 |
| agent.save_interval |  | 100 | 100 | 100 | 100 |
| env.episode_length_s |  | 20.0 | 20.0 | 20.0 | 20.0 |
| env.scale_rewards_by_dt |  | true | true | true | true |

## 시뮬레이션

| 이름 | 설명 | 공식 원본 값 | 공식 재현 학습 | 진척 보상 학습 | 대조군 |
| --- | --- | --- | --- | --- | --- |
| env.scene.num_envs |  | 1 | ★ 1024 | ★ 1024 | ★ 1024 |
| env.decimation |  | 4 | 4 | 4 | 4 |
| env.sim.nconmax |  | 48 | 48 | 48 | 48 |
| env.sim.njmax |  | 1500 | 1500 | 1500 | 1500 |
| env.sim.ls_parallel |  | true | true | true | true |
| env.sim.contact_sensor_maxmatch |  | 500 | 500 | 500 | 500 |
| env.sim.mujoco.timestep |  | 0.005 | 0.005 | 0.005 | 0.005 |
| env.sim.mujoco.integrator |  | "implicitfast" | "implicitfast" | "implicitfast" | "implicitfast" |
| env.sim.mujoco.impratio |  | 1.0 | 1.0 | 1.0 | 1.0 |
| env.sim.mujoco.cone |  | "pyramidal" | "pyramidal" | "pyramidal" | "pyramidal" |
| env.sim.mujoco.jacobian |  | "auto" | "auto" | "auto" | "auto" |
| env.sim.mujoco.solver |  | "newton" | "newton" | "newton" | "newton" |
| env.sim.mujoco.iterations |  | 10 | 10 | 10 | 10 |
| env.sim.mujoco.tolerance |  | 1e-08 | 1e-08 | 1e-08 | 1e-08 |
| env.sim.mujoco.ls_iterations |  | 20 | 20 | 20 | 20 |
| env.sim.mujoco.ls_tolerance |  | 0.01 | 0.01 | 0.01 | 0.01 |
| env.sim.mujoco.ccd_iterations |  | 500 | 500 | 500 | 500 |
| env.sim.mujoco.gravity |  | [0.0,0.0,-9.81] | [0.0,0.0,-9.81] | [0.0,0.0,-9.81] | [0.0,0.0,-9.81] |
| env.sim.mujoco.multiccd |  | false | false | false | false |
| env.sim.nan_guard.enabled |  | false | false | false | false |
| env.sim.nan_guard.buffer_size |  | 100 | 100 | 100 | 100 |
| env.sim.nan_guard.output_dir |  | "/tmp/mjlab/nan_dumps" | "/tmp/mjlab/nan_dumps" | "/tmp/mjlab/nan_dumps" | "/tmp/mjlab/nan_dumps" |
| env.sim.nan_guard.max_envs_to_dump |  | 5 | 5 | 5 | 5 |
| 정책 주기 (초) | 물리 한 스텝 시간 × decimation | 0.02 | 0.02 | 0.02 | 0.02 |

## 지형 커리큘럼

| 이름 | 설명 | 공식 원본 값 | 공식 재현 학습 | 진척 보상 학습 | 대조군 |
| --- | --- | --- | --- | --- | --- |
| env.curriculum.terrain_levels.func |  | "src.tasks.velocity.mdp.curriculums.terrain_levels_vel" | "src.tasks.velocity.mdp.curriculums.terrain_levels_vel" | "src.tasks.velocity.mdp.curriculums.terrain_levels_vel" | "src.tasks.velocity.mdp.curriculums.terrain_levels_vel" |
| env.curriculum.terrain_levels.params.command_name |  | "twist" | "twist" | "twist" | "twist" |
| env.scene.terrain.max_init_terrain_level |  | 5 | 5 | 5 | 5 |
| env.scene.terrain.terrain_generator.seed |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.curriculum |  | true | true | true | true |
| env.scene.terrain.terrain_generator.size |  | [8.0,8.0] | [8.0,8.0] | [8.0,8.0] | [8.0,8.0] |
| env.scene.terrain.terrain_generator.border_width |  | 20.0 | 20.0 | 20.0 | 20.0 |
| env.scene.terrain.terrain_generator.border_height |  | 1.0 | 1.0 | 1.0 | 1.0 |
| env.scene.terrain.terrain_generator.num_rows |  | 10 | 10 | 10 | 10 |
| env.scene.terrain.terrain_generator.num_cols |  | 20 | 20 | 20 | 20 |
| env.scene.terrain.terrain_generator.color_scheme |  | "height" | "height" | "height" | "height" |
| env.scene.terrain.terrain_generator.sub_terrains.flat.proportion |  | 0.2 | 0.2 | 0.2 | 0.2 |
| env.scene.terrain.terrain_generator.sub_terrains.flat.size |  | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] |
| env.scene.terrain.terrain_generator.sub_terrains.flat.flat_patch_sampling |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs.proportion |  | 0.2 | 0.2 | 0.2 | 0.2 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs.size |  | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs.flat_patch_sampling |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs.border_width |  | 1.0 | 1.0 | 1.0 | 1.0 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs.step_height_range |  | [0.0,0.1] | [0.0,0.1] | [0.0,0.1] | [0.0,0.1] |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs.step_width |  | 0.3 | 0.3 | 0.3 | 0.3 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs.platform_width |  | 3.0 | 3.0 | 3.0 | 3.0 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs.holes |  | false | false | false | false |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs_inv.proportion |  | 0.2 | 0.2 | 0.2 | 0.2 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs_inv.size |  | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs_inv.flat_patch_sampling |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs_inv.border_width |  | 1.0 | 1.0 | 1.0 | 1.0 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs_inv.step_height_range |  | [0.0,0.1] | [0.0,0.1] | [0.0,0.1] | [0.0,0.1] |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs_inv.step_width |  | 0.3 | 0.3 | 0.3 | 0.3 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs_inv.platform_width |  | 3.0 | 3.0 | 3.0 | 3.0 |
| env.scene.terrain.terrain_generator.sub_terrains.pyramid_stairs_inv.holes |  | false | false | false | false |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.proportion |  | 0.1 | 0.1 | 0.1 | 0.1 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.size |  | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.flat_patch_sampling |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.slope_range |  | [0.0,1.0] | [0.0,1.0] | [0.0,1.0] | [0.0,1.0] |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.platform_width |  | 2.0 | 2.0 | 2.0 | 2.0 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.inverted |  | false | false | false | false |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.border_width |  | 0.25 | 0.25 | 0.25 | 0.25 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.horizontal_scale |  | 0.1 | 0.1 | 0.1 | 0.1 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.vertical_scale |  | 0.005 | 0.005 | 0.005 | 0.005 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope.base_thickness_ratio |  | 1.0 | 1.0 | 1.0 | 1.0 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.proportion |  | 0.1 | 0.1 | 0.1 | 0.1 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.size |  | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.flat_patch_sampling |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.slope_range |  | [0.0,1.0] | [0.0,1.0] | [0.0,1.0] | [0.0,1.0] |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.platform_width |  | 2.0 | 2.0 | 2.0 | 2.0 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.inverted |  | true | true | true | true |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.border_width |  | 0.25 | 0.25 | 0.25 | 0.25 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.horizontal_scale |  | 0.1 | 0.1 | 0.1 | 0.1 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.vertical_scale |  | 0.005 | 0.005 | 0.005 | 0.005 |
| env.scene.terrain.terrain_generator.sub_terrains.hf_pyramid_slope_inv.base_thickness_ratio |  | 1.0 | 1.0 | 1.0 | 1.0 |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.proportion |  | 0.1 | 0.1 | 0.1 | 0.1 |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.size |  | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.flat_patch_sampling |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.noise_range |  | [0.02,0.1] | [0.02,0.1] | [0.02,0.1] | [0.02,0.1] |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.noise_step |  | 0.02 | 0.02 | 0.02 | 0.02 |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.downsampled_scale |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.horizontal_scale |  | 0.1 | 0.1 | 0.1 | 0.1 |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.vertical_scale |  | 0.005 | 0.005 | 0.005 | 0.005 |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.base_thickness_ratio |  | 1.0 | 1.0 | 1.0 | 1.0 |
| env.scene.terrain.terrain_generator.sub_terrains.random_rough.border_width |  | 0.25 | 0.25 | 0.25 | 0.25 |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.proportion |  | 0.1 | 0.1 | 0.1 | 0.1 |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.size |  | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] | [10.0,10.0] |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.flat_patch_sampling |  | 없음 | 없음 | 없음 | 없음 |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.amplitude_range |  | [0.0,0.2] | [0.0,0.2] | [0.0,0.2] | [0.0,0.2] |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.num_waves |  | 4 | 4 | 4 | 4 |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.horizontal_scale |  | 0.1 | 0.1 | 0.1 | 0.1 |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.vertical_scale |  | 0.005 | 0.005 | 0.005 | 0.005 |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.base_thickness_ratio |  | 0.25 | 0.25 | 0.25 | 0.25 |
| env.scene.terrain.terrain_generator.sub_terrains.wave_terrain.border_width |  | 0.25 | 0.25 | 0.25 | 0.25 |
| env.scene.terrain.terrain_generator.difficulty_range |  | [0.0,1.0] | [0.0,1.0] | [0.0,1.0] | [0.0,1.0] |
| env.scene.terrain.terrain_generator.add_lights |  | true | true | true | true |

## 명령 범위

| 이름 | 설명 | 공식 원본 값 | 공식 재현 학습 | 진척 보상 학습 | 대조군 |
| --- | --- | --- | --- | --- | --- |
| env.commands.twist.resampling_time_range |  | [3.0,8.0] | [3.0,8.0] | [3.0,8.0] | [3.0,8.0] |
| env.commands.twist.debug_vis |  | true | true | true | true |
| env.commands.twist.entity_name |  | "robot" | "robot" | "robot" | "robot" |
| env.commands.twist.heading_command |  | true | true | true | true |
| env.commands.twist.heading_control_stiffness |  | 0.5 | 0.5 | 0.5 | 0.5 |
| env.commands.twist.rel_standing_envs |  | 0.05 | 0.05 | 0.05 | 0.05 |
| env.commands.twist.rel_heading_envs |  | 1.0 | 1.0 | 1.0 | 1.0 |
| env.commands.twist.init_velocity_prob |  | 0.0 | 0.0 | 0.0 | 0.0 |
| env.commands.twist.ranges.lin_vel_x |  | [-1.0,2.0] | [-1.0,2.0] | [-1.0,2.0] | [-1.0,2.0] |
| env.commands.twist.ranges.lin_vel_y |  | [-1.0,1.0] | [-1.0,1.0] | [-1.0,1.0] | [-1.0,1.0] |
| env.commands.twist.ranges.ang_vel_z |  | [-1.0,1.0] | [-1.0,1.0] | [-1.0,1.0] | [-1.0,1.0] |
| env.commands.twist.ranges.heading |  | [-3.141592653589793,3.141592653589793] | [-3.141592653589793,3.141592653589793] | [-3.141592653589793,3.141592653589793] | [-3.141592653589793,3.141592653589793] |
| env.commands.twist.viz.z_offset |  | 1.55 | 1.55 | 1.55 | 1.55 |
| env.commands.twist.viz.scale |  | 0.5 | 0.5 | 0.5 | 0.5 |
| env.curriculum.command_vel.func |  | "src.tasks.velocity.mdp.curriculums.commands_vel" | "src.tasks.velocity.mdp.curriculums.commands_vel" | "src.tasks.velocity.mdp.curriculums.commands_vel" | "src.tasks.velocity.mdp.curriculums.commands_vel" |
| env.curriculum.command_vel.params.command_name |  | "twist" | "twist" | "twist" | "twist" |
| env.curriculum.command_vel.params.velocity_stages |  | [{"step":0,"lin_vel_x":[-0.5,1.0],"lin_vel_y":[-0.5,0.5],"ang_vel_z":[-1.0,1.0]},{"step":120000,"lin_vel_x":[-1.0,2.0],"lin_vel_y":[-1.0,1.0]}] | [{"step":0,"lin_vel_x":[-0.5,1.0],"lin_vel_y":[-0.5,0.5],"ang_vel_z":[-1.0,1.0]},{"step":120000,"lin_vel_x":[-1.0,2.0],"lin_vel_y":[-1.0,1.0]}] | [{"step":0,"lin_vel_x":[-0.5,1.0],"lin_vel_y":[-0.5,0.5],"ang_vel_z":[-1.0,1.0]},{"step":120000,"lin_vel_x":[-1.0,2.0],"lin_vel_y":[-1.0,1.0]}] | [{"step":0,"lin_vel_x":[-0.5,1.0],"lin_vel_y":[-0.5,0.5],"ang_vel_z":[-1.0,1.0]},{"step":120000,"lin_vel_x":[-1.0,2.0],"lin_vel_y":[-1.0,1.0]}] |
