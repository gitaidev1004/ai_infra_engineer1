"""운영 자동화 프로젝트의 표준 폴더 구조를 만드는 프로그램."""
from pathlib import Path

LAYOUT = ["opstool", "scripts", "api", "logs", "reports"]
GITIGNORE = ".venv/\n__pycache__/\n*.pyc\nlogs/\nreports/\n"

base = Path.cwd() / "ops_project"
for name in LAYOUT:
    (base / name).mkdir(parents=True, exist_ok=True)
    (base / name / ".gitkeep").touch(exist_ok=True)
    print(f"[폴더] {name}")
path = base / ".gitignore"
if path.exists():
    print("[유지] .gitignore (이미 있음)")
else:
    path.write_text(GITIGNORE, encoding="utf-8")
    print("[파일] .gitignore")
