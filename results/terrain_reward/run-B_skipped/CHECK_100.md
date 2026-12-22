# 100회 사전 확인

판정 · foot_gait / body_orientation_l2 절댓값 비율 45.22배

37,001 → 37,101회. 가중치 적용 Episode_Reward의 업데이트별 산술평균.
크기 비교에는 action_rate_l2를 제외한 점수의 절댓값을 사용했다. 절댓값 0.000001 미만은 거의 0으로 기록한다.

| 항목 | 평균 |
|---|---:|
| `track_linear_velocity` | +0.173505 |
| `track_angular_velocity` | +0.241014 |
| `body_orientation_l2` | -0.005558 |
| `pose` | +0.169941 |
| `body_ang_vel` | -0.015957 |
| `angular_momentum` | -0.021277 |
| `is_terminated` | -0.069234 |
| `joint_acc_l2` | -0.125291 |
| `joint_pos_limits` | -0.037912 |
| `action_rate_l2` | -0.736133 |
| `foot_gait` | +0.251337 |
| `foot_clearance` | -0.136676 |
| `foot_slip` | -0.018202 |
| `soft_landing` | -0.023877 |
| `stand_still` | -0.015631 |
| `self_collisions` | -0.010323 |
| `forward_progress` | +0.117236 |
| `line_tracking` | +0.234355 |
