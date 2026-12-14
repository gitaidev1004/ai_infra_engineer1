"""운영체제와 서버 식별 정보를 수집하는 프로그램."""
import getpass
import os
import platform
import socket
from datetime import datetime

def collect() -> dict:
    return {
        "운영체제": f"{platform.system()} {platform.release()}",
        "처리구조": platform.machine(),
        "호스트이름": socket.gethostname(),
        "로그인계정": getpass.getuser(),
        "논리CPU수": os.cpu_count(),
        "수집시각": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

for key, value in collect().items():
    print(f"  {key:<10}: {value}")
