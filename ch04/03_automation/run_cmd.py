"""subprocess로 운영체제 명령을 실행하고 결과를 확인하는 프로그램."""
import subprocess
import sys

def run(command: list[str]) -> None:
    try:
        r = subprocess.run(command, capture_output=True, text=True,
                           timeout=5, check=False)
    except FileNotFoundError:
        print(f"[실패] {command[0]} → 명령을 찾을 수 없다")
        return
    mark = "성공" if r.returncode == 0 else "실패"
    print(f"[{mark}] {' '.join(command)} → 종료 코드 {r.returncode}")
    print("    " + (r.stdout or r.stderr).strip().splitlines()[0])

run([sys.executable, "--version"])
run(["not_exist_cmd"])
run(["ls", "/no/such/folder"])
