"""서비스 주소를 환경 변수에서 읽어 한곳에서 관리한다."""
import os

DEFAULTS = {"INFER_URL": "http://192.168.20.21:8001",
            "DB_HOST": "192.168.30.31",
            "REDIS_URL": "redis://192.168.30.41:6379/0"}

def get(name: str) -> str:
    """환경 변수를 먼저 보고, 없으면 기본값을 돌려준다."""
    value = os.environ.get(name, DEFAULTS.get(name))
    if value is None:
        raise KeyError(f"알 수 없는 설정 이름: {name}")
    return value

if __name__ == "__main__":
    for key in DEFAULTS:
        src = "환경변수" if key in os.environ else "기본값"
        print(f"{key:<10} = {get(key):<40} ({src})")
