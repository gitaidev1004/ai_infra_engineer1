"""수집한 자원 정보를 JSON과 CSV 파일로 저장하는 모듈."""
import csv
import json
from datetime import datetime
from pathlib import Path
DATA_DIR = Path(__file__).resolve().parent / "data"
CSV_HEADER = ["collected_at", "hostname", "cpu_percent", "load_1min",
              "mem_percent", "disk_percent", "disk_free_gb", "net_recv_mb"]
def flatten(s):
    disk = s["disk"][0] if s["disk"] else {"percent": 0, "free_gb": 0}
    return {"collected_at": s["collected_at"], "hostname": s["hostname"],
            "cpu_percent": s["cpu"]["percent"],
            "load_1min": s["cpu"]["load_1min"],
            "mem_percent": s["memory"]["percent"],
            "disk_percent": disk["percent"], "disk_free_gb": disk["free_gb"],
            "net_recv_mb": s["network"]["recv_mb"]}
def save_json(snapshot):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / f"metrics_{datetime.now():%Y%m%d_%H%M%S}.json"
    path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
def append_csv(snapshot):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / f"metrics_{datetime.now():%Y%m%d}.csv"
    is_new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as fp:
        writer = csv.DictWriter(fp, fieldnames=CSV_HEADER)
        if is_new:
            writer.writeheader()
        writer.writerow(flatten(snapshot))
    return path
if __name__ == "__main__":
    from collector import collect_all
    data = collect_all(["/"])
    jp, cp = save_json(data), append_csv(data)
    print("JSON 저장:", jp.name, f"({jp.stat().st_size} 바이트)")
    print("CSV  저장:", cp.name,
          f"({sum(1 for _ in cp.open(encoding='utf-8'))}줄)")
