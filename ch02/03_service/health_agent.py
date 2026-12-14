"""서버 상태를 일정 주기로 기록하는 상주 프로그램."""
import os
import signal
import time
from datetime import datetime

INTERVAL = int(os.environ.get("AGENT_INTERVAL", "30"))
LOG_PATH = os.environ.get("AGENT_LOG", "/var/log/health_agent.log")
running = True


def on_signal(signum, frame) -> None:
    """종료 신호를 받으면 반복을 멈추도록 표시한다."""
    global running
    running = False


def read_metric() -> str:
    """부하 평균과 가용 메모리를 한 줄로 만든다."""
    with open("/proc/loadavg", encoding="utf-8") as f:
        load = " ".join(f.read().split()[:3])
    with open("/proc/meminfo", encoding="utf-8") as f:
        avail = [l for l in f if l.startswith("MemAvailable:")][0].split()[1]
    return f"load={load}  mem_available={int(avail) // 1024}MB"


def write_log(message: str) -> None:
    """시각을 붙여 화면과 로그 파일에 함께 기록한다."""
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {message}"
    print(line, flush=True)
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except PermissionError:
        pass


def main() -> None:
    signal.signal(signal.SIGTERM, on_signal)
    signal.signal(signal.SIGINT, on_signal)
    write_log(f"health_agent 시작 (pid={os.getpid()}, 주기={INTERVAL}초)")
    while running:
        write_log(read_metric())
        for _ in range(INTERVAL):
            if not running:
                break
            time.sleep(1)
    write_log("health_agent 정상 종료")


if __name__ == "__main__":
    main()
