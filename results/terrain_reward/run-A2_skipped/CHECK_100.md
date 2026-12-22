# 100회 사전 확인

판정 · stride_length / body_orientation_l2 절댓값 비율 39.23배

37,001 → 37,101회. 가중치 적용 Episode_Reward의 업데이트별 산술평균.
크기 비교에는 action_rate_l2를 제외한 점수의 절댓값을 사용했다. 절댓값 0.000001 미만은 거의 0으로 기록한다.

| 항목 | 평균 |
|---|---:|
| `track_linear_velocity` | +0.170212 |
| `track_angular_velocity` | +0.219883 |
| `body_orientation_l2` | -0.006756 |
| `pose` | +0.152927 |
| `body_ang_vel` | -0.017764 |
| `angular_momentum` | -0.024882 |
| `is_terminated` | -0.079187 |
| `joint_acc_l2` | -0.139479 |
| `joint_pos_limits` | -0.050496 |
| `action_rate_l2` | -0.785328 |
| `foot_gait` | +0.243499 |
| `foot_clearance` | -0.155665 |
| `foot_slip` | -0.022835 |
| `soft_landing` | -0.026491 |
| `stand_still` | -0.019007 |
| `self_collisions` | -0.013133 |
| `forward_progress` | +0.129397 |
| `line_tracking` | +0.225759 |
| `stride_length` | +0.265022 |
| `torso_lean` | +0.256999 |
