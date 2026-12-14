"""디스크 사용량과 네트워크 상태를 수집하는 프로그램."""
import shutil
import socket
import time

import psutil

for part in psutil.disk_partitions(all=False):
    try:
        use = shutil.disk_usage(part.mountpoint)
    except PermissionError:
        continue
    pct = use.used / use.total * 100 if use.total else 0.0
    print(f"  {part.device[:12]:<14}{part.mountpoint[:14]:<16}"
          f"{use.total / 1024 ** 3:8.1f} GB{pct:7.1f}%")

for name, addrs in psutil.net_if_addrs().items():
    for a in addrs:
        if a.family == socket.AF_INET:          # IPv4 주소만 고른다
            print(f"  {name:<12}: {a.address}")

before = psutil.net_io_counters()
time.sleep(1.0)
after = psutil.net_io_counters()
print(f"  수신 {(after.bytes_recv - before.bytes_recv) / 1024:.1f} KB/s"
      f" / 송신 {(after.bytes_sent - before.bytes_sent) / 1024:.1f} KB/s")
