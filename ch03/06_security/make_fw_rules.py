"""서버 역할에 맞는 ufw 명령을 만들어 출력한다."""
import sys

MGMT, DMZ, SVC = "10.0.0.0/8", "192.168.10.0/24", "192.168.20.0/24"
POLICY = {
    "proxy": [("80", "any"), ("443", "any"), ("22022", MGMT)],
    "api": [("8000", DMZ), ("22022", MGMT)],
    "gpu": [("8001", SVC), ("9400", "192.168.10.50"), ("22022", MGMT)],
    "db": [("5432", SVC), ("22022", MGMT)],
}

def build(role: str) -> list[str]:
    """역할 이름을 받아 ufw 명령 목록을 돌려준다."""
    if role not in POLICY:
        raise KeyError(f"모르는 역할: {role}")
    lines = ["sudo ufw default deny incoming"]
    for port, src in POLICY[role]:
        lines.append(f"sudo ufw allow {port}/tcp" if src == "any"
                     else f"sudo ufw allow from {src} to any "
                          f"port {port} proto tcp")
    return lines + ["sudo ufw --force enable"]

if __name__ == "__main__":
    role = sys.argv[1] if len(sys.argv) > 1 else "api"
    print(f"# 역할: {role}")
    print("\n".join(build(role)))
