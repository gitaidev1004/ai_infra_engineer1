"""임계치를 넘은 항목을 찾아 경고를 남기는 프로그램."""
import json
import sys
from datetime import datetime
from pathlib import Path
BASE = Path(__file__).resolve().parent
sys.path.append(str(BASE.parent / "03_collect"))
from collector import collect_all  # noqa: E402
RULE_FILE = BASE / "thresholds.json"
ALERT_LOG = BASE / "logs" / "alert.log"
MARK = {"CRITICAL": "[!!]", "WARNING": "[! ]", "OK": "[ok]"}
def load_rules():
    return json.loads(RULE_FILE.read_text(encoding="utf-8"))
def extract(s):
    return {"cpu_percent": s["cpu"]["percent"], "mem_percent": s["memory"]["percent"],
            "disk_percent": s["disk"][0]["percent"],
            "load_per_core": round(s["cpu"]["load_1min"] / max(1, s["cpu"]["core_count"]), 2)}
def evaluate(values, rules):
    out = []
    for key, rule in rules.items():
        v = values.get(key, 0)
        level = ("CRITICAL" if v >= rule["critical"]
                 else "WARNING" if v >= rule["warning"] else "OK")
        out.append({"item": key, "value": v, "level": level,
                    "warning": rule["warning"], "critical": rule["critical"]})
    return out
def write_alerts(results):
    bad = [r for r in results if r["level"] != "OK"]
    if bad:
        ALERT_LOG.parent.mkdir(parents=True, exist_ok=True)
        with ALERT_LOG.open("a", encoding="utf-8") as fp:
            for r in bad:
                fp.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {r['level']} "
                         f"{r['item']}={r['value']} (기준 {r['warning']}"
                         f"/{r['critical']})\n")
    return len(bad)
def main():
    rules = load_rules()
    values = extract(collect_all(["/"]))
    for pair in sys.argv[1:]:            # 시험용: cpu_percent=82.4 처럼 지정
        key, _, val = pair.partition("=")
        if key in rules:
            values[key] = float(val)
    results = evaluate(values, rules)
    print(f"{'항목':<16}{'현재값':>8}{'경고':>7}{'위험':>7}  판정")
    for r in results:
        print(f"{r['item']:<16}{r['value']:>8}{r['warning']:>7}"
              f"{r['critical']:>7}  {MARK[r['level']]} {r['level']}")
    count = write_alerts(results)
    print(f"경고 {count}건을 alert.log 에 기록했다." if count else "임계치를 넘은 항목이 없다.")
    return 1 if any(r["level"] == "CRITICAL" for r in results) else 0
if __name__ == "__main__":
    sys.exit(main())
