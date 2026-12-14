"""수집 기록과 로그를 모아 하루치 운영 보고서를 만드는 프로그램."""
import csv
import statistics
import sys
from datetime import datetime
from pathlib import Path
BASE = Path(__file__).resolve().parent
sys.path.append(str(BASE))
sys.path.append(str(BASE.parent / "03_collect"))
from alert import evaluate, extract, load_rules  # noqa: E402
from collector import collect_all  # noqa: E402
from log_collect import summarize  # noqa: E402
DATA_DIR = BASE.parent / "03_collect" / "data"
REPORT_DIR = BASE / "reports"
COLS = ("cpu_percent", "mem_percent", "disk_percent")
def load_history(day):
    path = DATA_DIR / f"metrics_{day}.csv"
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as fp:
        return list(csv.DictReader(fp))
def build_report(day):
    rows, logs = load_history(day), summarize()
    judged = evaluate(extract(collect_all(["/"])), load_rules())
    worst = max(judged, key=lambda r: ("OK", "WARNING", "CRITICAL").index(r["level"]))
    out = [f"# 일일 인프라 운영 보고서 ({day})", "",
           f"- 작성 {datetime.now():%Y-%m-%d %H:%M:%S} / 수집 {len(rows)}건", "",
           "## 1. 자원 사용률 요약", "",
           "| 항목 | 평균 | 최대 | 최소 |", "|---|---|---|---|"]
    for col in COLS:
        v = [float(r[col]) for r in rows if r.get(col)] or [0.0]
        out.append(f"| {col} | {round(statistics.fmean(v), 1)}% | "
                   f"{round(max(v), 1)}% | {round(min(v), 1)}% |")
    out += ["", "## 2. 임계치 판정 (현재)", "", "| 항목 | 현재값 | 기준 | 판정 |", "|---|---|---|---|"]
    out += [f"| {r['item']} | {r['value']} | {r['warning']}/{r['critical']}"
            f" | {r['level']} |" for r in judged]
    out += ["", "## 3. 로그 집계", "", "- " + ", ".join(f"{lv} {logs['total'][lv]}건"
                             for lv in ("CRITICAL", "ERROR", "WARNING", "INFO")),
            "", "## 4. 특이 사항", ""]
    out += [f"- {ln}" for ln in logs["problems"]] or ["- 오류 로그가 없었다."]
    out += ["", "## 5. 조치 및 건의", "", "- 모든 항목이 정상 범위다." if worst["level"] == "OK"
            else f"- {worst['item']} 항목이 {worst['level']} 상태다. 점검이 필요하다.",
            "- 다음 점검 예정: 익일 09:00 정기 점검", ""]
    return "\n".join(out)
def main():
    day = sys.argv[1] if len(sys.argv) > 1 else f"{datetime.now():%Y%m%d}"
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    path = REPORT_DIR / f"ops_report_{day}.md"
    path.write_text(build_report(day), encoding="utf-8")
    print(path.read_text(encoding="utf-8"))
    print(f"[저장] {path.name}  ({path.stat().st_size} 바이트)")
if __name__ == "__main__":
    main()
