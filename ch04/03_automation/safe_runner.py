"""예외 처리와 실행 기록(로그)을 갖춘 자동화 실행기."""
import logging
import shutil
import sys
from pathlib import Path

Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)-8s] %(message)s", datefmt="%H:%M:%S",
    handlers=[logging.StreamHandler(),
              logging.FileHandler("logs/runner.log", encoding="utf-8")])
log = logging.getLogger("runner")

def run_task(name: str, func) -> bool:
    try:
        result = func()
    except FileNotFoundError as err:
        log.error("작업 실패: %s | 파일 없음 → %s", name, err.filename)
        return False
    except Exception as err:
        log.critical("작업 중단: %s | %s", name, err)
        return False
    log.info("작업 성공: %s | %s", name, result)
    return True

tasks = [("디스크 확인", lambda: f"여유 {shutil.disk_usage('/').free / 1024**3:.1f} GB"),
         ("설정 파일 읽기", lambda: Path("없는파일.conf").read_text())]
ok = sum(run_task(n, f) for n, f in tasks)
log.info("전체 %d개 중 %d개 성공", len(tasks), ok)
sys.exit(0 if ok == len(tasks) else 1)
