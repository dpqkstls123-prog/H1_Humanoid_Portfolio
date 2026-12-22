# 100회 사전 확인

판정 · stride_length / body_orientation_l2 절댓값 비율 37.93배

37,001 → 37,101회. 가중치 적용 Episode_Reward의 업데이트별 산술평균.
크기 비교에는 action_rate_l2를 제외한 점수의 절댓값을 사용했다. 절댓값 0.000001 미만은 거의 0으로 기록한다.

| 항목 | 평균 |
|---|---:|
| `track_linear_velocity` | +0.159003 |
| `track_angular_velocity` | +0.204120 |
| `body_orientation_l2` | -0.006784 |
| `pose` | +0.140658 |
| `body_ang_vel` | -0.016916 |
| `angular_momentum` | -0.023864 |
| `is_terminated` | -0.083562 |
| `joint_acc_l2` | -0.127815 |
| `joint_pos_limits` | -0.046295 |
| `action_rate_l2` | -0.728717 |
| `foot_gait` | +0.227275 |
| `foot_clearance` | -0.143145 |
| `foot_slip` | -0.020925 |
| `soft_landing` | -0.024235 |
| `stand_still` | -0.015579 |
| `self_collisions` | -0.009455 |
| `forward_progress` | +0.123750 |
| `line_tracking` | +0.209786 |
| `stride_length` | +0.257328 |
| `torso_lean` | +0.236653 |
