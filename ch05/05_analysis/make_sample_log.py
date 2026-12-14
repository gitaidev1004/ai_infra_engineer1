"""분석 실습에 쓸 샘플 로그를 만든다. 씨앗값이 고정되어 결과가 항상 같다."""
import random
from datetime import datetime, timedelta
from pathlib import Path
LOG_PATH = Path("ch05/logs/sample.log")
# (레벨, 로거, 메시지 틀, 뽑힐 가중치)
PATTERNS = [
    ("INFO", "ai.api", "요청 수신 req={r} len={n}", 30),
    ("INFO", "ai.infer", "요청 처리 완료 req={r} elapsed={n}ms", 40),
    ("WARNING", "ai.infer", "응답 지연 req={r} elapsed={n}ms", 10),
    ("ERROR", "ai.infer", "추론 실패 req={r} CUDA out of memory", 8),
    ("ERROR", "ai.db", "DB 연결 실패 req={r} Connection timed out", 6),
    ("ERROR", "ai.api", "입력 검증 실패 req={r} ValidationError", 4),
    ("CRITICAL", "ai.infer", "모델 적재 실패 req={r} FileNotFoundError", 2),
]
random.seed(20260311)
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
now, lines = datetime(2026, 3, 11, 9, 0, 0), []
for _ in range(300):
    now += timedelta(seconds=random.randint(1, 20))
    lv, lg, tmpl, _w = random.choices(PATTERNS, [p[3] for p in PATTERNS])[0]
    msg = tmpl.format(r=f"A{random.randint(1000, 9999)}", n=random.randint(100, 9000))
    lines.append(f"{now:%Y-%m-%d %H:%M:%S} {lv:<8} {lg:<9} {msg}")
LOG_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"샘플 로그 생성: {LOG_PATH} ({len(lines)}줄)")
print(f"기간: {lines[0][:19]} ~ {lines[-1][:19]}")
