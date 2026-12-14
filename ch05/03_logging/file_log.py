"""운영에서 바로 쓸 수 있는 파일 로그 설정 — 예외까지 함께 남긴다."""
import logging
import sys
from pathlib import Path
LOG_DIR = Path("ch05/logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)
FMT = logging.Formatter("%(asctime)s %(levelname)-8s %(name)-10s %(message)s",
                        datefmt="%Y-%m-%d %H:%M:%S")
log = logging.getLogger("ai.infer")
log.setLevel(logging.INFO)
log.propagate = False
for h in (logging.FileHandler(LOG_DIR / "ai-infer.log", "a", "utf-8"),
          logging.StreamHandler(sys.stdout)):
    h.setFormatter(FMT)
    log.addHandler(h)
def load_model(path: str) -> None:
    """모델 파일을 읽는 척하면서 실패 상황을 만들어 본다."""
    log.info("모델 적재 시작 path=%s", path)
    try:
        with open(path, "rb") as f:
            f.read(16)
    except FileNotFoundError:
        log.error("모델 파일을 찾을 수 없음 path=%s", path, exc_info=True)
log.info("서비스 시작 version=1.4.0")
load_model("ch05/models/llm-7b.safetensors")
log.warning("GPU 메모리 사용률 %d%% - 임계치 근접", 87)
