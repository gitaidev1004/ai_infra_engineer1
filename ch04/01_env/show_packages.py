"""필요한 패키지가 모두 설치되었는지 점검하는 프로그램."""
from importlib import metadata

REQUIRED = ["psutil", "requests", "fastapi", "uvicorn", "pydantic"]

def version_of(name: str) -> str:
    try:
        return metadata.version(name)
    except metadata.PackageNotFoundError:
        return "미설치"

for pkg in REQUIRED:
    print(f"{pkg:<10}{version_of(pkg)}")
missing = [n for n in REQUIRED if version_of(n) == "미설치"]
if missing:
    print("설치 명령: pip install " + " ".join(missing))
