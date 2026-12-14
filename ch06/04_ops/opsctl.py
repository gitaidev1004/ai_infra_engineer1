"""운영 관리 프로그램을 하나의 명령으로 묶어 주는 통합 실행기."""
import argparse
import sys
from datetime import datetime
from pathlib import Path
BASE = Path(__file__).resolve().parent
sys.path.append(str(BASE))
sys.path.append(str(BASE.parent / "03_collect"))
import alert, log_collect, report, server_status, service_check  # noqa: E402
COMMANDS = {"status": ("서버 자원 상태 조회", server_status.main),
            "service": ("서비스 실행 상태 확인", service_check.main),
            "log": ("로그 파일 수집 요약", log_collect.main),
            "alert": ("임계치 기반 경고 판정", alert.main),
            "report": ("일일 운영 보고서 생성", report.main)}
def main():
    parser = argparse.ArgumentParser(description="AI 인프라 운영 관리 프로그램")
    parser.add_argument("command", choices=[*COMMANDS, "all"], help="점검 항목")
    chosen = parser.parse_args().command
    sys.argv = [sys.argv[0]]      # 하위 프로그램이 옵션을 다시 읽지 않게 비운다
    print(f"[{datetime.now():%H:%M:%S}] opsctl {chosen} 시작")
    for name, (desc, func) in COMMANDS.items():
        if chosen in (name, "all"):
            print(f"\n>>> [{name}] {desc}")
            func()
    print(f"[{datetime.now():%H:%M:%S}] opsctl {chosen} 완료")
    return 0
if __name__ == "__main__":
    sys.exit(main())
