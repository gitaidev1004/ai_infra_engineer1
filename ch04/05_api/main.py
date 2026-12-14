"""FastAPI로 만든 서버 운영 정보 API."""
from fastapi import FastAPI, HTTPException, Query

import collector
from models import HealthOut, ResourceOut, ThresholdIn

app = FastAPI(title="AI 인프라 운영 API", version="0.1.0")
THRESHOLD = {"cpu": 80.0, "memory": 85.0, "disk": 90.0}

@app.get("/health", response_model=HealthOut, summary="생존 확인")
def health() -> HealthOut:
    """서버가 살아 있는지 알려 준다."""
    return HealthOut(status="ok")

@app.get("/status", summary="종합 판정")
def status() -> dict:
    """기준값과 비교해 정상·경고를 판정한 결과를 돌려준다."""
    data = collector.read_all("/").model_dump()
    detail = {k: {"value": data[k], "limit": v,
                  "state": "WARN" if data[k] >= v else "OK"}
              for k, v in THRESHOLD.items()}
    alerts = [k for k, d in detail.items() if d["state"] == "WARN"]
    return {"host": data["host"], "uptime_sec": collector.uptime_sec(),
            "overall": "WARN" if alerts else "OK", "detail": detail}

@app.get("/resource", response_model=ResourceOut, summary="자원 조회")
def resource(path: str = Query(default="/", description="디스크 경로")) -> ResourceOut:
    """CPU·메모리·디스크 사용률을 한 번에 돌려준다."""
    try:
        return collector.read_all(path)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"없는 경로이다: {path}")

@app.post("/threshold", summary="경고 기준 변경")
def set_threshold(body: ThresholdIn) -> dict:
    """경고 기준값을 바꾼다."""
    THRESHOLD.update(body.model_dump())
    return {"updated": True, "threshold": THRESHOLD}
