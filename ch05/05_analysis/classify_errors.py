"""오류 로그를 미리 정한 규칙으로 유형 분류하고 요약 보고서를 만든다."""
import re
from collections import Counter
from pathlib import Path
# (유형 이름, 찾을 패턴, 1차 조치)
RULES = [
    ("GPU 메모리 부족", r"CUDA out of memory|OutOfMemory", "동시 처리 수 축소"),
    ("DB 연결 실패", r"Connection timed out|could not connect", "DB 상태 확인"),
    ("입력 검증 실패", r"ValidationError|invalid input", "입력 규칙 안내"),
    ("모델 파일 문제", r"FileNotFoundError|No such file", "모델 경로·권한 확인"),
]
COMPILED = [(name, re.compile(pat), act) for name, pat, act in RULES]
def classify(msg: str) -> tuple[str, str]:
    """메시지를 보고 유형 이름과 1차 조치를 돌려준다."""
    for name, pattern, action in COMPILED:
        if pattern.search(msg):
            return name, action
    return "분류되지 않음", "로그 원문 직접 확인"
lines = [ln for ln in Path("ch05/logs/sample.log")
         .read_text(encoding="utf-8").splitlines() if ln]
errors = [ln for ln in lines if ln.split()[2] in {"ERROR", "CRITICAL"}]
counter, sample = Counter(), {}
for line in errors:
    counter[classify(line)[0]] += 1
    sample.setdefault(classify(line)[0], line)
total = sum(counter.values())
print(f"분석 대상 {len(lines)}줄 중 오류 {total}건\n")
print("유형             건수   비율   1차 조치")
for name, n in counter.most_common():
    print(f"{name:<14}{n:>5}건{n / total * 100:>6.1f}%   {classify(sample[name])[1]}")
top, top_n = counter.most_common(1)[0]
print(f"\n대표 사례: {sample[top]}")
print(f"[결론] '{top}'이 전체 오류의 {top_n / total * 100:.1f}%를 차지한다.")
