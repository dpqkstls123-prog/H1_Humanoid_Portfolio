# H1 학습 환경 이전 꾸러미

폴더 파일 총 784개, 533,119,573바이트(508.42 MiB)입니다.

1. ZIP을 학교 컴퓨터에 복사합니다. Ubuntu 터미널을 열어 SETUP.md 순서대로 설치합니다.
2. `bash verify.sh`로 학교 환경을 확인하고 VERIFY_RESULT.md를 읽습니다. 비교 허용 오차는 절대값 0.000001이며 GPU 메모리는 nvidia-smi 표본 중 최대값입니다.
3. 발표용 비교는 PARAMS.md 또는 params.csv를 엽니다. 원본과 다른 칸은 ★로 표시했습니다.

## 주요 파일

- unitree_rl_mjlab/ · 공식 Git 커밋 1425b15와 그 위의 이전용 커밋입니다. `git -C unitree_rl_mjlab log --oneline upstream-1425b15..HEAD`로 변경을 볼 수 있습니다.
- checkpoints/ · 공식 model_36000.pt, 진척 보상 model_37000.pt, 대조군 model_43000.pt. SHA256SUMS에 체크포인트별 해시가 있습니다.
- configs/ · 세 학습의 실제 config_snapshot.json입니다. 재개 경로는 원본 파일명만 남겼습니다.
- home_reference.json · 기존 집 평가에서 비교에 필요한 값만 담았습니다. 평지는 m/s, 12° 경사는 평지 3m 뒤 경사면 순전진 거리 m입니다.
- verify.sh · 학교 검증 시작 명령입니다. PARAMS.md와 params.csv는 발표 자료이며 requirements.txt는 설치 버전 목록입니다.
- SECURITY_SCAN.md · 키·토큰 패턴 검사 결과입니다. FILES.txt에 Git 내부 파일을 포함한 전체 파일 목록을 넣었습니다.

## 필요할 때 실행하는 명령

아래 명령은 설치를 끝내고 꾸러미 루트에서 실행합니다. 예시에 적힌 run-eval 및 run-progress는 새 폴더 이름입니다.

```bash
# ROBUST_EVAL 두 seed 묶음(12345~12349, 22345~22354), 평지·8°/12° 경사·5/10cm 계단
.venv/bin/python -B unitree_rl_mjlab/migration/evaluate.py checkpoints/progress/model_37000.pt run-eval --validate --save-replay

# 평지 3m 뒤 12° 경사로 진입하는 평가만 한 번
.venv/bin/python -B unitree_rl_mjlab/migration/evaluate.py checkpoints/progress/model_37000.pt run-slope --seeds 12345 --conditions slope12

# 저장 자세로 영상 렌더링
.venv/bin/python -B unitree_rl_mjlab/migration/render.py run-eval/trials/37000/slope12/12345 slope12.mp4

# 진척 보상 이어 학습과 감시. 대조군은 progress를 control로 바꾸고 새 출력 폴더 사용
.venv/bin/python -B unitree_rl_mjlab/migration/monitor.py progress 1024 46001 run-progress --resume checkpoints/official/model_36000.pt
```

감시기는 출력 폴더 안에 STATUS.md를 기록하고 체크포인트를 자동 정리합니다. 최근 5개와 파일 번호가 1000의 배수인 파일을 보관하며 종료 후 예약을 만들지 않습니다. 환경의 물리 및 난수 상태는 재개 시 다시 초기화됩니다. 공식 Git에는 원본 배포용 모델 자산이 들어 있습니다. 이 꾸러미에서 이어 학습에 사용하는 .pt는 위 3개입니다.
