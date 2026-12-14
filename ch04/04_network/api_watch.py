"""여러 API 서버의 상태를 차례로 점검해 보고서를 만드는 프로그램."""
import json
import time
from datetime import datetime
from pathlib import Path

import requests

TARGETS = {"운영 API": "http://127.0.0.1:8000/health.json",
           "없는 경로": "http://127.0.0.1:8000/no_such.json",
           "꺼진 서버": "http://127.0.0.1:9999/health"}

def check(name: str, url: str) -> dict:
    started = time.perf_counter()
    try:
        res = requests.get(url, timeout=2.0)
    except requests.RequestException as err:
        return {"name": name, "state": "DOWN", "code": None,
                "ms": None, "note": type(err).__name__}
    return {"name": name, "state": "UP" if res.status_code == 200 else "WARN",
            "code": res.status_code, "note": res.reason,
            "ms": round((time.perf_counter() - started) * 1000, 1)}

rows = [check(n, u) for n, u in TARGETS.items()]
for r in rows:
    print(f"  {r['name']:<10}{r['state']:<6}{str(r['code'] or '-'):>5}"
          f"{str(r['ms'] or '-'):>8}  {r['note']}")
print(f" 정상 {sum(r['state'] == 'UP' for r in rows)}개 / 전체 {len(rows)}개")
report = Path("reports/api_watch.json")
report.parent.mkdir(parents=True, exist_ok=True)
report.write_text(json.dumps({"checked_at": datetime.now().isoformat(timespec="seconds"),
                              "results": rows}, ensure_ascii=False, indent=2),
                  encoding="utf-8")
print(f" 보고서 저장: {report}")
