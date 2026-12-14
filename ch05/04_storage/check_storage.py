"""디스크 여유 공간과 폴더별 사용량을 한 번에 점검한다."""
import shutil
from pathlib import Path
TARGETS = ["ch05/models", "ch05/logs", "ch05/datasets"]
WARN = 80.0          # 사용률이 이 값을 넘으면 경고로 본다
def human(size: float) -> str:
    """바이트 수를 읽기 좋은 단위로 바꾼다."""
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:,.1f} {unit}"
        size /= 1024
u = shutil.disk_usage(".")
pct = u.used / u.total * 100
print(f"[디스크] 전체 {human(u.total)} / 사용 {human(u.used)} / 여유 {human(u.free)}")
print(f"         사용률 {pct:.1f}%  -> {'경고' if pct >= WARN else '정상'}\n")
print("[폴더별 사용량]")
for name in TARGETS:
    path = Path(name)
    if not path.exists():
        print(f"  {name:<22}{'(없음)':>12}")
        continue
    files = [p for p in path.rglob("*") if p.is_file()]
    print(f"  {name:<22}{len(files):>6}개"
          f"{human(sum(p.stat().st_size for p in files)):>14}")
