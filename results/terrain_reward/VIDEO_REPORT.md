# 발표용 비교 영상

보행 정책은 주말 SUMMARY가 집계한 각 실험 보고서의 최고 정책을 사용했다. 모방 실험에는 최고 정책 순위가 없어 각 실험의 GPU 학습 종료 체크포인트를 사용했다.

보행 비교는 seed 12345, 같은 초기 자세와 위치, 전진 명령 0.5 m/s, 동일한 지형과 카메라로 재생했다. 회전 명령은 기존 평가의 헤딩 보정식이다. v6은 경사 위 몸통 각도를 더 오래 비교하도록 두 정책의 출발점을 경사 시작 0.5 m 전으로 함께 옮겼다. 영상은 기존 주말 평가의 MuJoCo 재생 및 나란히 배치하는 방식을 확장했다.

모방 비교는 seed 42와 기존 평가의 관절 초기화 설정을 사용했다. 같은 위치에서 시작해 각 기준 동작을 추종했다. 기준 동작이 10초보다 짧아 끝 자세를 10초까지 유지했다. M2 장면은 단 높이 20.4 cm의 4단 계단이다.

전진 거리는 시작점 기준 월드 X 순변위, 최대 옆 이탈은 시작점 기준 월드 Y 절댓값의 최댓값이다. 낙상한 비교는 낙상 시점까지 측정하고 해당 자세를 영상 끝까지 유지했다. 몸통 pitch는 월드 좌표계의 몸통 자세에서 계산했다. v4에서 A는 같은 시도의 12.48초에 낙상해 10초 영상에는 옆 이탈까지만 담겼다.

## 영상 및 측정값

### 1. 12° 경사 · D/E/B

[v1_slope12_D_E_B.mp4](videos/v1_slope12_D_E_B.mp4) · 0.91 MB · [체크포인트 표기 파일](videos/checkpoints/v1_slope12_D_E_B__D_model_38000__E_model_39000__B_model_38000.mp4)

| 패널 | 체크포인트 또는 동작 파일 | 전진 거리 (m) | 낙상 또는 조기 종료 | 최대 옆 이탈 (m) |
|---|---|---:|---|---:|
| D 기준 | `run-D/attempt-0001/model_38000.pt` | 3.217 | 없음 | 1.109 |
| E 상체 숙임 | `run-E/attempt-0001/model_39000.pt` | 3.906 | 없음 | 1.418 |
| B 직선 추종 | `run-B/attempt-0001/model_38000.pt` | 4.129 | 없음 | 0.566 |

### 2. 평지 위쪽 · D/B

[v2_flat_topdown_D_B.mp4](videos/v2_flat_topdown_D_B.mp4) · 0.70 MB · [체크포인트 표기 파일](videos/checkpoints/v2_flat_topdown_D_B__D_model_38000__B_model_38000.mp4)

| 패널 | 체크포인트 또는 동작 파일 | 전진 거리 (m) | 낙상 또는 조기 종료 | 최대 옆 이탈 (m) |
|---|---|---:|---|---:|
| D 기준 | `run-D/attempt-0001/model_38000.pt` | 3.742 | 없음 | 1.019 |
| B 직선 추종 | `run-B/attempt-0001/model_38000.pt` | 5.778 | 없음 | 0.473 |

### 3. 평지 옆쪽 · D/C

[v3_flat_side_D_C.mp4](videos/v3_flat_side_D_C.mp4) · 1.09 MB · [체크포인트 표기 파일](videos/checkpoints/v3_flat_side_D_C__D_model_38000__C_model_45000.mp4)

| 패널 | 체크포인트 또는 동작 파일 | 전진 거리 (m) | 낙상 또는 조기 종료 | 최대 옆 이탈 (m) |
|---|---|---:|---|---:|
| D 기준 | `run-D/attempt-0001/model_38000.pt` | 3.742 | 없음 | 1.019 |
| C 보폭 | `run-C/attempt-0001/model_45000.pt` | 7.327 | 없음 | 0.501 |

### 4. 8° 경사 · D/A/F

[v4_slope8_D_A_F.mp4](videos/v4_slope8_D_A_F.mp4) · 1.13 MB · [체크포인트 표기 파일](videos/checkpoints/v4_slope8_D_A_F__D_model_38000__A_model_39000__F_model_38000.mp4)

| 패널 | 체크포인트 또는 동작 파일 | 전진 거리 (m) | 낙상 또는 조기 종료 | 최대 옆 이탈 (m) |
|---|---|---:|---|---:|
| D 기준 | `run-D/attempt-0001/model_38000.pt` | 3.528 | 없음 | 1.102 |
| A 보상 3종 | `run-A/attempt-0002/model_39000.pt` | 7.190 | 없음 | 2.434 |
| F 지형 기준 발 높이 | `run-F/attempt-0001/model_38000.pt` | 6.079 | 없음 | 2.454 |

### 5. 5 cm 계단 · D/E

[v5_stairs5cm_D_E.mp4](videos/v5_stairs5cm_D_E.mp4) · 1.09 MB · [체크포인트 표기 파일](videos/checkpoints/v5_stairs5cm_D_E__D_model_38000__E_model_39000.mp4)

| 패널 | 체크포인트 또는 동작 파일 | 전진 거리 (m) | 낙상 또는 조기 종료 | 최대 옆 이탈 (m) |
|---|---|---:|---|---:|
| D 기준 | `run-D/attempt-0001/model_38000.pt` | 3.471 | 없음 | 0.331 |
| E 상체 숙임 | `run-E/attempt-0001/model_39000.pt` | 2.892 | 없음 | 0.687 |

### 6. 12° 경사 몸통 확대 · D/E

[v6_slope12_lean_D_E.mp4](videos/v6_slope12_lean_D_E.mp4) · 0.75 MB · [체크포인트 표기 파일](videos/checkpoints/v6_slope12_lean_D_E__D_model_38000__E_model_39000.mp4)

| 패널 | 체크포인트 또는 동작 파일 | 전진 거리 (m) | 낙상 또는 조기 종료 | 최대 옆 이탈 (m) |
|---|---|---:|---|---:|
| D 기준 | `run-D/attempt-0001/model_38000.pt` | 2.774 | 없음 | 0.458 |
| E 상체 숙임 | `run-E/attempt-0001/model_39000.pt` | 3.089 | 없음 | 0.716 |

### 7. M1 기준 동작과 정책

[v7_m1_ref_vs_policy.mp4](videos/v7_m1_ref_vs_policy.mp4) · 0.23 MB · [체크포인트 표기 파일](videos/checkpoints/v7_m1_ref_vs_policy__ref_M1-flat-grounded__M1_model_36968.mp4)

| 패널 | 체크포인트 또는 동작 파일 | 전진 거리 (m) | 낙상 또는 조기 종료 | 최대 옆 이탈 (m) |
|---|---|---:|---|---:|
| 기준 동작 | `M1-flat-grounded.npz` | 2.036 | 없음 | 0.088 |
| M1 학습 정책 | `run-M1/attempt-0001/model_36968.pt` | 2.080 | 없음 | 0.142 |

### 8. M2 기준 동작과 정책

[v8_m2_ref_vs_policy.mp4](videos/v8_m2_ref_vs_policy.mp4) · 0.28 MB · [체크포인트 표기 파일](videos/checkpoints/v8_m2_ref_vs_policy__ref_stairs-3__M2_model_37980.mp4)

| 패널 | 체크포인트 또는 동작 파일 | 전진 거리 (m) | 낙상 또는 조기 종료 | 최대 옆 이탈 (m) |
|---|---|---:|---|---:|
| 기준 동작 | `stairs-3.npz` | 1.288 | 없음 | 0.107 |
| M2 학습 정책 | `run-M2/attempt-0001/model_37980.pt` | 1.464 | 없음 | 0.320 |

## 결과 폴더의 PNG

- [SUMMARY_pass_counts.png](SUMMARY_pass_counts.png)
- [mimic/M2_stair_scene.png](mimic/M2_stair_scene.png)
- [run-A/pass_counts.png](run-A/pass_counts.png)
- [run-A2/pass_counts.png](run-A2/pass_counts.png)
- [run-A3/pass_counts.png](run-A3/pass_counts.png)
- [run-B/pass_counts.png](run-B/pass_counts.png)
- [run-C/pass_counts.png](run-C/pass_counts.png)
- [run-D/pass_counts.png](run-D/pass_counts.png)
- [run-E/pass_counts.png](run-E/pass_counts.png)
- [run-F/pass_counts.png](run-F/pass_counts.png)

모방 재평가 수치와 보정 원인은 [MIMIC_REPORT.md](mimic/MIMIC_REPORT.md)에 기록했다.
