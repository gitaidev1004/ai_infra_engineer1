"""서버 응답시간을 여러 번 측정해 통계를 내는 프로그램."""
import socket
import statistics
import time

HOST, PORT, COUNT = "127.0.0.1", 8000, 5

def measure_once() -> float | None:
    started = time.perf_counter()
    try:
        with socket.create_connection((HOST, PORT), timeout=2.0):
            pass
    except OSError:
        return None
    return (time.perf_counter() - started) * 1000

values = []
for n in range(1, COUNT + 1):
    spent = measure_once()
    print(f"  {n}회차: " + ("실패" if spent is None else f"{spent:7.2f} ms"))
    if spent is not None:
        values.append(spent)
    time.sleep(0.2)
if values:
    print(f"  성공 {len(values)}/{COUNT}  최소 {min(values):.2f} / "
          f"평균 {statistics.mean(values):.2f} / 최대 {max(values):.2f} ms")
