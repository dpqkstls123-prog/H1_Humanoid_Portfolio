# 100회 사전 확인

판정 · foot_gait / body_orientation_l2 절댓값 비율 43.39배

37,001 → 37,101회. 가중치 적용 Episode_Reward의 업데이트별 산술평균.
크기 비교에는 action_rate_l2를 제외한 점수의 절댓값을 사용했다. 절댓값 0.000001 미만은 거의 0으로 기록한다.

| 항목 | 평균 |
|---|---:|
| `track_linear_velocity` | +0.181506 |
| `track_angular_velocity` | +0.240969 |
| `body_orientation_l2` | -0.005757 |
| `pose` | +0.171355 |
| `body_ang_vel` | -0.015978 |
| `angular_momentum` | -0.022053 |
| `is_terminated` | -0.069422 |
| `joint_acc_l2` | -0.126941 |
| `joint_pos_limits` | -0.039729 |
| `action_rate_l2` | -0.732075 |
| `foot_gait` | +0.249811 |
| `foot_clearance` | -0.142307 |
| `foot_slip` | -0.019026 |
| `soft_landing` | -0.024135 |
| `stand_still` | -0.017506 |
| `self_collisions` | -0.008840 |
| `forward_progress` | +0.123593 |
