"""서버 상태를 한 번에 점검해 합격/불합격을 판정하는 프로그램."""
import shutil
import socket
import sys

import psutil

LIMIT = {"cpu": 80.0, "memory": 85.0, "disk": 90.0}
PORTS = [22, 80, 8000]

def check_port(port: int, host: str = "127.0.0.1") -> tuple[bool, str]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1.0)
        opened = sock.connect_ex((host, port)) == 0
    return opened, f"{host}:{port} {'열림' if opened else '닫힘'}"

use = shutil.disk_usage("/")
values = {"cpu": psutil.cpu_percent(interval=1.0),
          "memory": psutil.virtual_memory().percent,
          "disk": use.used / use.total * 100}
results = [(v < LIMIT[k], f"{k} 사용률 {v:.1f}%") for k, v in values.items()]
results += [check_port(p) for p in PORTS]
for ok, message in results:
    print(f"  [{'PASS' if ok else 'FAIL'}] {message}")
passed = sum(ok for ok, _ in results)
print(f" 결과: {passed}/{len(results)} 항목 통과")
sys.exit(0 if passed == len(results) else 1)
