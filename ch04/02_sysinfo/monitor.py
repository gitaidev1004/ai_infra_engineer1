"""서버 자원을 한 번에 수집해 JSON 파일로 남기는 프로그램."""
import json
import shutil
import socket
from datetime import datetime
from pathlib import Path

import psutil

THRESHOLD = {"cpu": 80.0, "memory": 85.0, "disk": 90.0}

def snapshot(root: str = "/") -> dict:
    use = shutil.disk_usage(root)
    return {"host": socket.gethostname(),
            "time": datetime.now().isoformat(timespec="seconds"),
            "cpu": psutil.cpu_percent(interval=1.0),
            "memory": psutil.virtual_memory().percent,
            "disk": round(use.used / use.total * 100, 1)}

data = snapshot("/")
print(f"[{data['time']}] {data['host']}")
for key, limit in THRESHOLD.items():
    print(f"  {key:<8}: {data[key]:5.1f}%  (기준 {limit}%)")
alerts = [k for k, limit in THRESHOLD.items() if data[k] >= limit]
print("[판정]", "정상" if not alerts else "경고: " + ", ".join(alerts))
Path("reports").mkdir(exist_ok=True)
out = Path("reports") / datetime.now().strftime("snapshot_%Y%m%d_%H%M%S.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"결과 저장: {out}")
