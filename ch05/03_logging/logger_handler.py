"""Logger 하나에 Handler 두 개를 붙여 화면과 파일에 따로 기록한다."""
import logging
from pathlib import Path
LOG_DIR = Path("ch05/logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)
log = logging.getLogger("ai.infer")
log.setLevel(logging.DEBUG)     # 로거는 가장 낮은 레벨까지 통과시킨다
log.propagate = False           # 상위 로거로 중복 전달하지 않는다
console = logging.StreamHandler()                 # ① 화면용 — 간결하게
console.setLevel(logging.WARNING)
console.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
fh = logging.FileHandler(LOG_DIR / "service.log", encoding="utf-8")  # ② 파일용
fh.setLevel(logging.INFO)
fh.setFormatter(logging.Formatter(
    "%(asctime)s %(levelname)-8s %(name)-10s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"))
log.addHandler(console)
log.addHandler(fh)
log.debug("GPU 사용률 61% - 화면에도 파일에도 남지 않는다")
log.info("요청 수신 req=A401 len=238")
log.warning("응답 지연 req=A402 elapsed=4168ms")
log.error("추론 실패 req=A317 CUDA out of memory")
print("--- 기록 끝. 파일을 확인해 보자 ---")
