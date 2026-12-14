"""서비스가 실제로 살아 있는지 세 가지 방법으로 확인하는 프로그램."""
import socket
import subprocess
import urllib.error
import urllib.request
STATES = ("active", "inactive", "failed", "activating", "deactivating")
SERVICES = [("AI 운영 API", "ai-ops-api", 8000, "http://127.0.0.1:8000/health"),
            ("Nginx", "nginx", 80, None),
            ("PostgreSQL", "postgresql", 5432, None)]
def unit_state(unit):
    try:
        out = subprocess.run(["systemctl", "is-active", unit],
                             capture_output=True, text=True, timeout=5)
        return out.stdout.strip() if out.stdout.strip() in STATES else "unknown"
    except (OSError, subprocess.TimeoutExpired):
        return "unknown"
def port_open(port, host="127.0.0.1"):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1.0)
        return sock.connect_ex((host, port)) == 0
def health_ok(url):
    if not url:
        return "-"
    try:
        with urllib.request.urlopen(url, timeout=2) as res:
            return f"{res.status} OK" if res.status == 200 else str(res.status)
    except urllib.error.HTTPError as exc:
        return f"{exc.code} ERR"
    except (urllib.error.URLError, OSError):
        return "응답 없음"
def main():
    print(f"{'서비스':<12}{'유닛':<11}{'포트':<7}{'연결':<7}{'상태 점검':<10}판정")
    for name, unit, port, url in SERVICES:
        opened = port_open(port)
        health = health_ok(url) if opened else "-"
        ok = opened and health in ("-", "200 OK")
        print(f"{name:<12}{unit_state(unit):<11}{port:<7}"
              f"{('열림' if opened else '닫힘'):<7}{health:<10}"
              f"{'정상' if ok else '점검 필요'}")
if __name__ == "__main__":
    main()
