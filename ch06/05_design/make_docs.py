"""인프라 설계 문서(서버 사양서·운영 매뉴얼)를 자동으로 만드는 프로그램."""
from datetime import date
from pathlib import Path
OUT_DIR = Path(__file__).resolve().parent / "docs"
HEAD = ["서버명", "역할", "CPU", "메모리", "디스크", "IP"]
SERVERS = [ ["ai-web-01", "Nginx 리버스 프록시", "2 코어", "4 GB", "50 GB", "10.0.10.11"],
    ["ai-app-01", "FastAPI 애플리케이션", "8 코어", "16 GB", "200 GB", "10.0.20.11"],
    ["ai-db-01", "PostgreSQL 데이터베이스", "4 코어", "16 GB", "500 GB", "10.0.30.11"],
]
MANUAL = [("1. 서비스 개요", ["서비스 목적", "담당자와 연락 체계", "운영 시간"]),
          ("2. 일일 점검", ["자원 사용률 확인", "서비스 상태 확인", "오류 로그 확인"]),
          ("3. 시작과 종료", ["시작 순서", "종료 순서", "재시작 후 확인"]),
          ("4. 백업과 복구", ["백업 주기", "보관 위치", "복구 절차"]),
          ("5. 장애 대응", ["등급 구분", "연락 순서", "보고서 작성"])]
def write(name, lines):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / name
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path
def spec_lines():
    total_cpu = sum(int(s[2].split()[0]) for s in SERVERS)
    total_mem = sum(int(s[3].split()[0]) for s in SERVERS)
    return ([f"# 서버 사양서 (작성일 {date.today()})", "",
             "| " + " | ".join(HEAD) + " |", "|---" * len(HEAD) + "|"]
            + ["| " + " | ".join(s) + " |" for s in SERVERS]
            + ["", f"- 서버 {len(SERVERS)}대 / CPU 합계 {total_cpu} 코어" f" / 메모리 합계 {total_mem} GB"])
def manual_lines():
    lines = [f"# AI 서비스 운영 매뉴얼 (작성일 {date.today()})", ""]
    for title, items in MANUAL:
        lines += [f"## {title}", ""] + [f"- [ ] {i}" for i in items] + [""]
    return lines
if __name__ == "__main__":
    for path in (write("server_spec.md", spec_lines()), write("ops_manual.md", manual_lines())):
        print(f"[생성] {path.name:<16} {path.stat().st_size:>5} 바이트")
