"""shutil로 디스크 용량을 확인하고 오래된 로그를 정리하는 프로그램."""
import os
import shutil
import time
from datetime import datetime, timedelta
from pathlib import Path

LOG_DIR = Path("work_sample/logs")
BACKUP = Path("work_sample/backup")
KEEP_DAYS = 7

total, used, free = shutil.disk_usage("/")
print(f"전체 {total / 1024**3:.1f} GB / 여유 {free / 1024**3:.1f} GB"
      f" ({used / total * 100:.1f}% 사용)")

old = LOG_DIR / "app-2026-11-21.log"             # 실습용 오래된 파일
old.write_text("오래된 로그\n", encoding="utf-8")
os.utime(old, (time.time() - 10 * 86400,) * 2)   # 수정 시각을 10일 전으로

BACKUP.mkdir(parents=True, exist_ok=True)
limit = datetime.now() - timedelta(days=KEEP_DAYS)
for path in LOG_DIR.glob("*.log"):
    if datetime.fromtimestamp(path.stat().st_mtime) < limit:
        shutil.move(str(path), BACKUP / path.name)
        print(f"[이동] {path.name}")
name = shutil.make_archive("work_sample/logs_backup", "zip", BACKUP)
print(f"압축 생성: {Path(name).name} ({Path(name).stat().st_size} 바이트)")
