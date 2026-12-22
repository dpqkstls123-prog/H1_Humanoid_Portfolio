# 100회 사전 확인

판정 · stride_length / body_orientation_l2 절댓값 비율 39.44배

37,001 → 37,101회. 가중치 적용 Episode_Reward의 업데이트별 산술평균.
크기 비교에는 action_rate_l2를 제외한 점수의 절댓값을 사용했다. 절댓값 0.000001 미만은 거의 0으로 기록한다.

| 항목 | 평균 |
|---|---:|
| `track_linear_velocity` | +0.164005 |
| `track_angular_velocity` | +0.215908 |
| `body_orientation_l2` | -0.006524 |
| `pose` | +0.151759 |
| `body_ang_vel` | -0.017253 |
| `angular_momentum` | -0.023700 |
| `is_terminated` | -0.081398 |
| `joint_acc_l2` | -0.132229 |
| `joint_pos_limits` | -0.044780 |
| `action_rate_l2` | -0.741054 |
| `foot_gait` | +0.236949 |
| `foot_clearance` | -0.151730 |
| `foot_slip` | -0.021555 |
| `soft_landing` | -0.024951 |
| `stand_still` | -0.014823 |
| `self_collisions` | -0.010685 |
| `forward_progress` | +0.123067 |
| `line_tracking` | +0.219931 |
| `stride_length` | +0.257279 |
| `torso_lean` | +0.249487 |
