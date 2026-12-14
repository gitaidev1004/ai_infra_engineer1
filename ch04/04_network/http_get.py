"""requests로 HTTP 요청을 보내 응답을 확인하는 프로그램."""
import requests

BASE = "http://127.0.0.1:8000"

def get_json(url: str) -> dict | None:
    try:
        res = requests.get(url, timeout=3.0)
        res.raise_for_status()          # 400·500대면 예외를 낸다
    except requests.ConnectionError:
        print(f"[실패] 서버에 연결할 수 없다: {url}")
    except requests.HTTPError as err:
        print(f"[실패] 응답 코드 {err.response.status_code}")
    else:
        return res.json()
    return None

res = requests.get(f"{BASE}/health.json", timeout=3.0)
print(f"상태 {res.status_code} {res.reason} / "
      f"{res.elapsed.total_seconds() * 1000:.1f} ms / "
      f"{res.headers.get('Content-Type')}")
for key, value in (get_json(f"{BASE}/health.json") or {}).items():
    print(f"  {key:<10}: {value}")
get_json(f"{BASE}/없는주소.json")
get_json("http://127.0.0.1:9999/health")
