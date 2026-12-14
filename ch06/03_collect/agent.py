"""정해진 간격으로 자원을 수집해 저장하는 수집 에이전트."""
import argparse
import signal
import sys
import time
from collector import collect_all
from storage import append_csv, save_json
running = True
def stop(signum, frame):
    global running
    running = False
    print(f"\n종료 신호({signum})를 받아 수집을 멈춘다.")
def run_once(count):
    s = collect_all(["/"])
    save_json(s)
    append_csv(s)
    print(f"[{count:>3}] {s['collected_at']}  CPU {s['cpu']['percent']:5.1f}%"
          f"  MEM {s['memory']['percent']:5.1f}%"
          f"  DISK {s['disk'][0]['percent']:5.1f}%")
def main():
    parser = argparse.ArgumentParser(description="자원 수집 에이전트")
    parser.add_argument("--interval", type=int, default=60, help="수집 간격(초)")
    parser.add_argument("--count", type=int, default=0, help="수집 횟수(0이면 무한)")
    args = parser.parse_args()
    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)
    print(f"수집 간격 {args.interval}초 / 횟수 {args.count or '무한'} 으로 시작한다.")
    done = 0
    while running:
        done += 1
        run_once(done)
        if args.count and done >= args.count:
            break
        for _ in range(args.interval):   # 1초씩 나누어 자야 바로 멈출 수 있다
            if not running:
                break
            time.sleep(1)
    print(f"총 {done}회 수집하고 종료한다.")
    return 0
if __name__ == "__main__":
    sys.exit(main())
