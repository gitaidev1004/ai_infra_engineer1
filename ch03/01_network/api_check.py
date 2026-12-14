"""AI API 서버의 상태와 응답 시간을 확인하는 점검 스크립트."""
import time
import requests

TARGET, TIMEOUT = "https://httpbin.org/get", 5.0

def check(url: str) -> dict:
    """url에 GET 요청을 보내고 결과를 사전으로 돌려준다."""
    started = time.perf_counter()
    try:
        res = requests.get(url, timeout=TIMEOUT)
        ms = (time.perf_counter() - started) * 1000
        return {"ok": res.status_code == 200,
                "code": res.status_code, "ms": round(ms, 1)}
    except requests.exceptions.Timeout:
        return {"ok": False, "code": 0, "ms": TIMEOUT * 1000}
    except requests.exceptions.RequestException:
        return {"ok": False, "code": -1, "ms": 0.0}

if __name__ == "__main__":
    r = check(TARGET)
    print(f"{TARGET} → {'정상' if r['ok'] else '실패'} "
          f"(코드 {r['code']}, {r['ms']}ms)")
