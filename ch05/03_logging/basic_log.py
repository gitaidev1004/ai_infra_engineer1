"""logging 모듈의 가장 간단한 사용법 — 다섯 가지 레벨을 모두 남겨 본다."""
import logging
# 기록 기준 레벨과 한 줄의 모양을 한 번에 정한다.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)-8s %(name)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S")
logging.debug("입력 토큰 수 238개 - 자세한 확인용")
logging.info("모델 적재 완료 model=llm-7b")
logging.warning("응답 지연 req=A402 elapsed=4168ms")
logging.error("추론 실패 req=A317 CUDA out of memory")
logging.critical("모델 파일을 찾을 수 없어 서비스를 시작할 수 없음")
