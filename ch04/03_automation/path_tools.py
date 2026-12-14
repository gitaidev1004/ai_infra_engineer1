"""pathlib로 파일과 폴더를 다루는 프로그램."""
from datetime import datetime
from pathlib import Path

WORK = Path("work_sample/logs")
WORK.mkdir(parents=True, exist_ok=True)
(WORK / "app.log").write_text("시작\n정상\n", encoding="utf-8")
(WORK / "error.log").write_text("오류 1건\n", encoding="utf-8")

for path in sorted(WORK.rglob("*")):
    stat = path.stat()
    when = datetime.fromtimestamp(stat.st_mtime).strftime("%m-%d %H:%M")
    print(f"  {str(path):<28}{stat.st_size:>5} B  {when}")

target = WORK / "app.log"
print(f"이름 {target.name} / 확장자 {target.suffix} / 부모 {target.parent}")
logs = list(WORK.rglob("*.log"))
print(f"로그 {len(logs)}개, 합계 {sum(p.stat().st_size for p in logs)} 바이트")
