# 52 m 순환 코스 실험

- [COURSE_REPORT.md](COURSE_REPORT.md): 코스 구성·경로 추종·지형별 보상·기준 평가 및 후속 실험 과정
- [baseline_summary.csv](baseline_summary.csv) / `baseline_trials.csv` / `baseline_segments.csv`: 기존 정책들의 코스별 결과
- `t1_* / t4_* / t5_*`: 후속 정책들의 완료율, 코스 구간별 통과율, trial 자료
- `T1_evaluation_summary.json`, `T4_evaluation_summary.json`: 별도 지형 시험 요약
- `t1-check-attempt-*/`: 초기 점검, 설정 스냅샷, 수치 로그 및 restore 검증
- [reward_means.csv](reward_means.csv), [reward_check_metrics.jsonl](reward_check_metrics.jsonl): 100회 보상 점검 자료
- [WEEKEND_SUMMARY.md](WEEKEND_SUMMARY.md), `weekend-T*/`: 후속 평가 보고서

코스는 쉬움(8°/5cm), 기본(12°/5cm), 도전(12°/10cm)으로 나뉩니다. 이 폴더의 T1/T4/T5 자료는 개발 중 개별 시험 결과로, 최종 발표의 seed 43 평가와 구분됩니다.

[코스 생성 및 경로 추종](../../code/course/) · [최종 코스 시연](https://dpqkstls123-prog.github.io/H1_Humanoid_Portfolio/humanoid/#course)
