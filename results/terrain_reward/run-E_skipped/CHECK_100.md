# 100회 사전 확인

판정 · torso_lean / body_orientation_l2 절댓값 비율 51.98배

37,001 → 37,101회. 가중치 적용 Episode_Reward의 업데이트별 산술평균.
크기 비교에는 action_rate_l2를 제외한 점수의 절댓값을 사용했다. 절댓값 0.000001 미만은 거의 0으로 기록한다.

| 항목 | 평균 |
|---|---:|
| `track_linear_velocity` | +0.169716 |
| `track_angular_velocity` | +0.241653 |
| `body_orientation_l2` | -0.005259 |
| `pose` | +0.170399 |
| `body_ang_vel` | -0.015801 |
| `angular_momentum` | -0.021616 |
| `is_terminated` | -0.067925 |
| `joint_acc_l2` | -0.128491 |
| `joint_pos_limits` | -0.039425 |
| `action_rate_l2` | -0.750614 |
| `foot_gait` | +0.253297 |
| `foot_clearance` | -0.144371 |
| `foot_slip` | -0.018745 |
| `soft_landing` | -0.024715 |
| `stand_still` | -0.015988 |
| `self_collisions` | -0.009457 |
| `forward_progress` | +0.116722 |
| `torso_lean` | +0.273408 |
