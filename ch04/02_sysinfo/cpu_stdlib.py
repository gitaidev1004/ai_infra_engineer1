"""psutil 없이 표준 라이브러리만으로 CPU 사용률을 구한다(리눅스용)."""
import time
from pathlib import Path

def read_times() -> tuple[int, int]:
    first = Path("/proc/stat").read_text().split("\n")[0]
    f = [int(v) for v in first.split()[1:]]
    return sum(f), f[3] + f[4]

for n in range(1, 4):
    t1, i1 = read_times()
    time.sleep(1.0)
    t2, i2 = read_times()
    print(f"  {n}회차: {(1 - (i2 - i1) / (t2 - t1)) * 100:5.1f}%")
