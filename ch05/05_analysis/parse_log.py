"""로그 한 줄을 구조화된 자료(딕셔너리)로 바꾸고, 통계와 CSV를 만든다."""
import csv
import re
from datetime import datetime
from pathlib import Path
OUT_CSV = Path("ch05/logs/parsed.csv")
FMT = "%Y-%m-%d %H:%M:%S"
RE_LINE = re.compile(r"^(?P<ts>\S+ \S+)\s+(?P<level>[A-Z]+)\s+"
                     r"(?P<logger>\S+)\s+(?P<msg>.+)$")
def parse(line: str) -> dict | None:
    """한 줄을 딕셔너리로 바꾼다. 형식이 맞지 않으면 None을 돌려준다."""
    m = RE_LINE.match(line)
    if not m:
        return None
    row = m.groupdict()
    req = re.search(r"req=(A\d{4})", row["msg"])
    el = re.search(r"elapsed=(\d+)ms", row["msg"])
    row["req"] = req.group(1) if req else ""
    row["elapsed_ms"] = int(el.group(1)) if el else 0
    return row
raw = [ln for ln in Path("ch05/logs/sample.log")
       .read_text(encoding="utf-8").splitlines() if ln]
rows = [r for ln in raw if (r := parse(ln))]
print(f"[읽기] 성공 {len(rows)}줄 / 형식 불일치 {len(raw) - len(rows)}줄")
first, last = (datetime.strptime(rows[i]["ts"], FMT) for i in (0, -1))
minutes = (last - first).total_seconds() / 60
print(f"[기간] {first:%H:%M:%S} ~ {last:%H:%M:%S} ({minutes:.0f}분), "
      f"분당 평균 {len(rows) / minutes:.1f}줄")
times = sorted(r["elapsed_ms"] for r in rows if r["elapsed_ms"])
print(f"[응답 시간] {len(times)}건  최소 {times[0]}ms  최대 {times[-1]}ms  "
      f"중앙값 {times[len(times) // 2]}ms  상위 5% {times[int(len(times) * .95)]}ms")
with open(OUT_CSV, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(f"[저장] {OUT_CSV} ({len(rows)}행)")
