"""오류가 몰린 구간을 '장애'로 묶어 이력 파일(CSV)로 관리한다."""
import csv
import re
from datetime import datetime, timedelta
from pathlib import Path
HISTORY = Path("ch05/logs/incidents.csv")
GAP = timedelta(minutes=3)     # 이 간격 안에 이어지면 같은 장애로 본다
MIN_COUNT = 3                  # 이만큼 모여야 장애로 등록한다
RE_LINE = re.compile(r"^(?P<ts>\S+ \S+)\s+(?P<level>ERROR|CRITICAL)\s+"
                     r"(?P<logger>\S+)\s+(?P<msg>.+)$")
errors = []
for line in Path("ch05/logs/sample.log").read_text(encoding="utf-8").splitlines():
    if m := RE_LINE.match(line):
        d = m.groupdict()
        d["ts"] = datetime.strptime(d["ts"], "%Y-%m-%d %H:%M:%S")
        errors.append(d)
groups: list[list[dict]] = []
for e in errors:
    if groups and e["ts"] - groups[-1][-1]["ts"] <= GAP:
        groups[-1].append(e)      # 가까우면 같은 장애에 덧붙인다
    else:
        groups.append([e])        # 멀면 새 장애를 시작한다
groups = [g for g in groups if len(g) >= MIN_COUNT]
records = [{"id": f"INC-{g[0]['ts']:%Y%m%d}-{i:02d}",
            "start": f"{g[0]['ts']:%H:%M:%S}", "end": f"{g[-1]['ts']:%H:%M:%S}",
            "minutes": round((g[-1]["ts"] - g[0]["ts"]).total_seconds() / 60, 1),
            "count": len(g),
            "level": "CRITICAL" if any(e["level"] == "CRITICAL" for e in g) else "ERROR",
            "logger": ",".join(sorted({e["logger"] for e in g}))}
           for i, g in enumerate(groups, start=1)]
with open(HISTORY, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(records[0]))
    w.writeheader()
    w.writerows(records)
print(f"오류 {len(errors)}건을 장애 {len(records)}건으로 묶었다.\n")
print("장애 번호           시작      지속   건수  최고레벨  관련 모듈")
for r in records:
    print(f"{r['id']:<18}{r['start']:<10}{r['minutes']:>5}분"
          f"{r['count']:>5}건  {r['level']:<9}{r['logger']}")
