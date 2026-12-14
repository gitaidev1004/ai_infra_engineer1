"""서버의 현재 상태를 한 화면에 보여 주는 운영 조회 프로그램."""
import sys
from datetime import datetime
from pathlib import Path
import psutil
sys.path.append(str(Path(__file__).resolve().parents[1] / "03_collect"))
from collector import collect_all  # noqa: E402
def bar(percent, width=20):
    filled = int(round(percent / 100 * width))
    return "#" * filled + "." * (width - filled)
def uptime_text():
    d = datetime.now() - datetime.fromtimestamp(psutil.boot_time())
    return f"{d.days}일 {d.seconds // 3600}시간 {d.seconds % 3600 // 60}분"
def top_processes(limit=3):
    rows = [(p.info["name"] or "?", p.info["memory_percent"] or 0.0)
            for p in psutil.process_iter(["name", "memory_percent"])]
    return sorted(rows, key=lambda r: r[1], reverse=True)[:limit]
def main():
    s = collect_all(["/"])
    cpu, mem, disk = s["cpu"], s["memory"], s["disk"][0]
    print("=" * 58)
    print(f" 서버 상태  {s['collected_at']}  ({s['hostname']})" f"  가동 {uptime_text()}")
    print(f" CPU  {cpu['percent']:5.1f}% [{bar(cpu['percent'])}] "
          f"{cpu['core_count']}코어 부하 {cpu['load_1min']}")
    print(f" MEM  {mem['percent']:5.1f}% [{bar(mem['percent'])}] "
          f"{mem['used_gb']}/{mem['total_gb']} GB")
    print(f" DISK {disk['percent']:5.1f}% [{bar(disk['percent'])}] " f"여유 {disk['free_gb']} GB")
    print(" 메모리 상위 : " + ", ".join(f"{n} {m:.1f}%" for n, m in top_processes()))
    print("=" * 58)
if __name__ == "__main__":
    main()
