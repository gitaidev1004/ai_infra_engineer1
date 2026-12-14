"""운영 자동화에 쓰이는 설정값을 한곳에 모아 둔 모듈."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]    # ai_infra 폴더

SETTINGS = {
    "log_dir": str(BASE_DIR / "logs"),
    "cpu_warn": 80.0,       # CPU 사용률 경고 기준(%)
    "mem_warn": 85.0,       # 메모리 사용률 경고 기준(%)
    "disk_warn": 90.0,      # 디스크 사용률 경고 기준(%)
}

def describe() -> str:
    return "\n".join(f"{k:<10}: {v}" for k, v in SETTINGS.items())
