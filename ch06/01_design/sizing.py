"""서비스 요구사항을 넣으면 필요한 서버 자원을 계산하는 산정 프로그램."""
import math
from dataclasses import dataclass
SECONDS_PER_DAY = 86400
@dataclass
class Requirement:
    daily_users: int          # 하루 이용자 수
    requests_per_user: int    # 1인당 하루 요청 수
    peak_factor: float        # 집중 배수
    latency_ms: int           # 요청 1건 처리 시간(밀리초)
    mem_per_worker_mb: int    # 작업자 1개의 메모리(MB)
    payload_kb: int           # 요청·응답 1건의 크기(KB)
    retention_days: int       # 보관 일수
def rps(req):
    avg = req.daily_users * req.requests_per_user / SECONDS_PER_DAY
    return round(avg, 2), round(avg * req.peak_factor, 2)
def workers(req):
    return max(2, math.ceil(rps(req)[1] / (1000 / req.latency_ms) * 1.3))
def sizing(req):
    w = workers(req)
    daily_mb = req.daily_users * req.requests_per_user * req.payload_kb / 1024
    return { "피크 RPS": f"{rps(req)[1]} 건/초", "작업자 수": f"{w} 개",
        "CPU": f"{max(2, math.ceil(w / 2))} 코어",
        "메모리": f"{max(4, math.ceil((w * req.mem_per_worker_mb / 1024 + 2) * 1.3))} GB",
        "대역폭": f"{round(rps(req)[1] * req.payload_kb * 8 / 1024 * 2, 2)} Mbps",
        "디스크": f"{math.ceil(daily_mb * req.retention_days / 1024 * 1.5) + 30} GB",
    }
if __name__ == "__main__":
    sample = Requirement(20000, 15, 8.0, 400, 400, 12, 90)
    print(f"하루 총 요청 {sample.daily_users * sample.requests_per_user:,}건 "
          f"/ 평균 {rps(sample)[0]} 건/초")
    for name, value in sizing(sample).items():
        print(f"  {name:<10}{value:>14}")
