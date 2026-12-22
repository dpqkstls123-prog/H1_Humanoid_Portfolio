# 순환 코스 MJCF 지형

[course.py](../course.py)에서 생성한 MuJoCo 지형 장면입니다. 중심선 13m × 13m, 통로 폭 2m의 경사·계단 코스 3종으로 구성됩니다.

| 파일 | 경사 | 계단 단 높이 |
|---|---:|---:|
| [course_easy.xml](course_easy.xml) | 8° | 5cm |
| [course_main.xml](course_main.xml) | 12° | 5cm |
| [course_challenge.xml](course_challenge.xml) | 12° | 10cm |

지형의 충돌 메시와 중심선, 구간 표식을 포함합니다. 로봇 모델과 보행 정책은 별도로 연결해야 합니다.

[코스 생성 및 경로 추종](../README.md) · [코스 시험 결과](../../../results/circular_course/README.md)
