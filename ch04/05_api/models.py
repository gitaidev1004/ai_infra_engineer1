"""API가 주고받는 데이터의 모양을 정의한 모듈(Pydantic 모델)."""
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

class HealthOut(BaseModel):
    status: Literal["ok", "warn", "down"] = "ok"
    service: str = "ai-infra-api"
    checked_at: datetime = Field(default_factory=datetime.now)

class ResourceOut(BaseModel):
    host: str
    cpu: float = Field(ge=0, le=100, description="CPU 사용률(%)")
    memory: float = Field(ge=0, le=100)
    disk: float = Field(ge=0, le=100)

class ThresholdIn(BaseModel):
    cpu: float = Field(default=80.0, ge=10, le=100)
    memory: float = Field(default=85.0, ge=10, le=100)
    disk: float = Field(default=90.0, ge=10, le=100)
