"""시각 기준으로 로그 파일을 자동 교체하는 TimedRotatingFileHandler 실습."""
import logging
import time
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path
LOG_DIR = Path("ch05/logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)
handler = TimedRotatingFileHandler(
    filename=LOG_DIR / "rotate.log",
    when="S", interval=5,   # 5초마다 회전 — 운영에서는 when="midnight"
    backupCount=3,          # 지난 파일은 3개까지만 보관
    encoding="utf-8")
handler.suffix = "%Y-%m-%d_%H-%M-%S"
handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)-8s %(message)s",
                                       datefmt="%H:%M:%S"))
log = logging.getLogger("ai.rotate")
log.setLevel(logging.INFO)
log.propagate = False
log.addHandler(handler)
for i in range(1, 13):
    log.info("요청 처리 완료 req=R%03d", i)
    time.sleep(2)
print("기록이 끝났다. 만들어진 파일 목록:")
for p in sorted(LOG_DIR.glob("rotate.log*")):
    print(f"  {p.name:<30} {p.stat().st_size:>5} bytes")
