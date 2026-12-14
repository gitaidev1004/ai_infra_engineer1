"""CPU·메모리·디스크 사용량을 한 번에 조사해 판정과 함께 출력한다."""
import os
import shutil
import time


def cpu_percent(interval: float = 1.0) -> float:
    """interval 초 동안의 평균 CPU 사용률(%)을 계산한다."""
    def snap():
        with open("/proc/stat", encoding="utf-8") as f:
            return [int(v) for v in f.readline().split()[1:]]
    a = snap()
    time.sleep(interval)
    b = snap()
    total = sum(b) - sum(a)
    idle = (b[3] - a[3]) + (b[4] - a[4])
    return 0.0 if total <= 0 else (total - idle) / total * 100


def judge(value: float, warn: float, crit: float) -> str:
    """값을 임계치와 비교해 한글 판정을 돌려준다."""
    return "위험" if value >= crit else ("주의" if value >= warn else "정상")


def main() -> None:
    with open("/proc/meminfo", encoding="utf-8") as f:
        mem = {l.split(":")[0]: int(l.split()[1]) // 1024 for l in f
               if l.split(":")[0] in ("MemTotal", "MemAvailable")}
    used = mem["MemTotal"] - mem["MemAvailable"]
    mpct = used / mem["MemTotal"] * 100
    cpu = cpu_percent()
    per = os.getloadavg()[0] / (os.cpu_count() or 1)

    print("=" * 46)
    print(f"CPU 사용률  : {cpu:6.1f} %   [{judge(cpu, 70, 90)}]")
    print(f"코어당 부하 : {per:6.2f}     [{judge(per * 100, 70, 100)}]")
    print(f"메모리      : {used}/{mem['MemTotal']}MB ({mpct:.1f}%)"
          f"  [{judge(mpct, 80, 90)}]")
    for path in ("/", "/var", "/data"):
        if os.path.exists(path):
            u = shutil.disk_usage(path)
            pct = u.used / u.total * 100
            print(f"{path:<8}{u.total / 1024**3:>9.1f}GB{pct:>7.1f}%   "
                  f"{judge(pct, 85, 90)}")
    print("=" * 46)


if __name__ == "__main__":
    main()
