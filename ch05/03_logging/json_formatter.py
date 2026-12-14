"""로그 한 건을 JSON 한 줄로 바꾸는 포매터를 직접 만들어 쓴다."""
import json
import logging
import sys
class JsonFormatter(logging.Formatter):
    """LogRecord를 JSON 한 줄로 바꾼다."""
    def format(self, record: logging.LogRecord) -> str:
        data = {"ts": self.formatTime(record, "%Y-%m-%dT%H:%M:%S"),
                "level": record.levelname, "logger": record.name,
                "msg": record.getMessage()}
        if record.exc_info:                   # 예외가 있으면 함께 담는다
            data["exc"] = self.formatException(record.exc_info)
        return json.dumps(data, ensure_ascii=False)
log = logging.getLogger("ai.infer")
log.setLevel(logging.INFO)
log.propagate = False
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
log.addHandler(handler)
log.info("요청 처리 완료 req=A401 elapsed=842ms")
log.warning("응답 지연 req=A402 elapsed=4168ms")
