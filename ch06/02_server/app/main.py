"""AI 서비스와 운영 상태를 함께 제공하는 FastAPI 서버."""
import sys
from datetime import datetime
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import database
from config import settings
from service import InputTooLong, analyze
sys.path.append(str(Path(__file__).resolve().parents[2] / "03_collect"))
from collector import collect_all  # noqa: E402
app = FastAPI(title=settings.app_name, version=settings.version)
STARTED_AT = datetime.now()
class PredictIn(BaseModel):
    text: str = Field(min_length=1, max_length=300, description="분석할 문장")
@app.get("/health")
def health():
    return {"status": "ok", "version": settings.version,
            "uptime_sec": round((datetime.now() - STARTED_AT).total_seconds(), 1)}
@app.get("/api/v1/metrics")
def metrics():
    return {"resource": collect_all(["/"]), "database": database.ping()}
@app.post("/api/v1/predict")
def predict(body: PredictIn):
    try:
        result = analyze(body.text)
    except InputTooLong as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    database.save_request("/api/v1/predict", len(body.text), result["label"], result["took_ms"])
    return result
