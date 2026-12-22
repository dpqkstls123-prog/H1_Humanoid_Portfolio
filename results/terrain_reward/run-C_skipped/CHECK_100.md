# 100회 사전 확인

판정 · stride_length / body_orientation_l2 절댓값 비율 37.51배

37,001 → 37,101회. 가중치 적용 Episode_Reward의 업데이트별 산술평균.
크기 비교에는 action_rate_l2를 제외한 점수의 절댓값을 사용했다. 절댓값 0.000001 미만은 거의 0으로 기록한다.

| 항목 | 평균 |
|---|---:|
| `track_linear_velocity` | +0.160907 |
| `track_angular_velocity` | +0.204259 |
| `body_orientation_l2` | -0.007331 |
| `pose` | +0.140066 |
| `body_ang_vel` | -0.017140 |
| `angular_momentum` | -0.023438 |
| `is_terminated` | -0.085564 |
| `joint_acc_l2` | -0.126168 |
| `joint_pos_limits` | -0.050713 |
| `action_rate_l2` | -0.703286 |
| `foot_gait` | +0.226054 |
| `foot_clearance` | -0.145670 |
| `foot_slip` | -0.020667 |
| `soft_landing` | -0.024386 |
| `stand_still` | -0.014857 |
| `self_collisions` | -0.010171 |
| `forward_progress` | +0.130368 |
| `stride_length` | +0.275004 |
