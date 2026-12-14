"""운영 API를 호출해 결과를 보기 좋게 정리하는 점검 프로그램."""
import requests

BASE = "http://127.0.0.1:8010"

def call(path: str) -> tuple[int, dict]:
    try:
        res = requests.get(BASE + path, timeout=3.0)
    except requests.RequestException as err:
        return 0, {"error": type(err).__name__}
    return res.status_code, res.json()

print("[생존 확인]", *call("/health"))
code, data = call("/resource")
if code == 200:
    print(f" {data['host']} 운영 정보")
    for key in ("cpu", "memory", "disk"):
        filled = int(data[key] / 100 * 20)
        print(f"  {key:<8}{data[key]:5.1f}%  " + "■" * filled + "□" * (20 - filled))
print("[없는 경로]", *call("/resource/none"))
