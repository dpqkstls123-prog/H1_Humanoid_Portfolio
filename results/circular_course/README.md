# 52 m 순환 코스 실험

- [COURSE_REPORT.md](COURSE_REPORT.md): 코스 구성·경로 추종·지형별 보상·기준 평가 및 후속 실험 과정
- [baseline_summary.csv](baseline_summary.csv) / `baseline_trials.csv` / `baseline_segments.csv`: 기존 정책들의 코스별 결과
- `t1_* / t4_* / t5_*`: 후속 정책들의 완료율, 코스 구간별 통과율, trial 자료
- `T1_evaluation_summary.json`, `T4_evaluation_summary.json`: 체크포인트 선택용 기본 시험(평지·8°·12° 경사·5cm 계단, 20회) 요약
- `t1-check-attempt-*/`: 초기 점검, 설정 스냅샷, 수치 로그 및 restore 검증
- [reward_means.csv](reward_means.csv), [reward_check_metrics.jsonl](reward_check_metrics.jsonl): 100회 보상 점검 자료
- [WEEKEND_SUMMARY.md](WEEKEND_SUMMARY.md), `weekend-T*/`: 후속 평가 보고서

코스는 쉬움(8°/5cm), 기본(12°/5cm), 도전(12°/10cm)으로 나뉩니다. 최종 발표에서 사용한 seed 43 정책이 T4입니다. T1은 T4와 같은 지형별 보상을 seed 42로 학습한 정책이고, T5는 같은 보상으로 47,000회 정책에서 1만 회를 더 학습한 정책입니다.

| 정책 | 쉬움 | 기본 | 도전 |
|---|---:|---:|---:|
| T4 (seed 43) | 5/5 | 5/5 | 0/5 |
| T1 (seed 42) | 4/5 | 2/5 | 0/5 |
| T5 (추가 학습) | 3/5 | 3/5 | 0/5 |

같은 설정의 T1과 T4가 기본 코스에서 2/5와 5/5로 갈려, 결과가 seed에 크게 흔들리는 것을 확인했습니다.

[코스 생성 및 경로 추종](../../code/course/) · [최종 코스 시연](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/#course)
