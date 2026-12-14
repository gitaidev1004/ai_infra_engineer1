"""API가 사용할 자원 수집 함수를 모아 둔 모듈."""
import shutil
import socket
import time

import psutil

from models import ResourceOut

START = time.time()

def uptime_sec() -> int:
    return int(time.time() - START)

def read_all(path: str = "/") -> ResourceOut:
    use = shutil.disk_usage(path)
    return ResourceOut(host=socket.gethostname(),
                       cpu=psutil.cpu_percent(interval=0.3),
                       memory=psutil.virtual_memory().percent,
                       disk=round(use.used / use.total * 100, 1))
