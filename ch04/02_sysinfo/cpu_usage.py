"""CPU 사용률을 측정해 막대그래프로 보여 주는 프로그램."""
import os

import psutil

def bar(percent: float, width: int = 30) -> str:
    filled = int(percent / 100 * width)
    return "■" * filled + "□" * (width - filled)

total = psutil.cpu_percent(interval=1.0)
print(f"전체 CPU : {total:5.1f}%  {bar(total)}")
for i, v in enumerate(psutil.cpu_percent(interval=1.0, percpu=True)):
    print(f"  코어 {i:<2} : {v:5.1f}%  {bar(v)}")
print(f"논리 {psutil.cpu_count()}개 / 물리 {psutil.cpu_count(logical=False)}개")
print("평균 부하 : %.2f / %.2f / %.2f" % os.getloadavg())
