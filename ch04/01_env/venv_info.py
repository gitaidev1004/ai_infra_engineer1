"""지금 실행 중인 파이썬이 가상환경인지 확인하는 프로그램."""
import os
import sys
from pathlib import Path

in_venv = sys.prefix != sys.base_prefix      # 두 값이 다르면 가상환경이다
print("가상환경 여부   :", "예" if in_venv else "아니오")
print("가상환경 이름   :", Path(sys.prefix).name if in_venv else "(없음)")
print("sys.prefix      :", sys.prefix)
print("sys.base_prefix :", sys.base_prefix)
print("VIRTUAL_ENV     :", os.environ.get("VIRTUAL_ENV", "(설정 없음)"))
