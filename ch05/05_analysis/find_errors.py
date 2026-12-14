"""로그에서 오류를 찾아 레벨별·모듈별·시간대별로 집계한다."""
from collections import Counter
from pathlib import Path
lines = [ln for ln in Path("ch05/logs/sample.log")
         .read_text(encoding="utf-8").splitlines() if ln]
print(f"전체 {len(lines)}줄을 읽었다.\n[레벨별 건수]")
for level, n in Counter(ln.split()[2] for ln in lines).most_common():
    ratio = n / len(lines) * 100
    print(f"  {level:<10}{n:>5}건 {ratio:>5.1f}%  {'#' * round(ratio / 2)}")
errors = [ln for ln in lines if ln.split()[2] in {"ERROR", "CRITICAL"}]
print(f"\n[오류 합계] {len(errors)}건 "
      f"(전체의 {len(errors) / len(lines) * 100:.1f}%)\n[오류를 낸 모듈]")
for name, n in Counter(ln.split()[3] for ln in errors).most_common():
    print(f"  {name:<12}{n:>5}건")
print("\n[10분 단위 오류 분포]")
for bucket, n in sorted(Counter(f"{ln[11:13]}:{ln[14]}0~" for ln in errors).items()):
    print(f"  {bucket}  {n:>4}건  {'*' * n}")
