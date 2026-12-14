"""모델 파일을 날짜별 폴더로 백업하고, 체크섬으로 무결성을 확인한다."""
import hashlib
import shutil
from datetime import datetime
from pathlib import Path
SRC = Path("ch05/models")          # 원본이 있는 곳
ROOT = Path("ch05/backup")         # 백업을 모아 두는 곳
KEEP = 3                           # 보관할 백업 세대 수
def sha256(path: Path) -> str:
    """파일의 체크섬을 구한다. 큰 파일도 1MB씩 나눠 읽는다."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 20):
            h.update(block)
    return h.hexdigest()
dest = ROOT / f"{datetime.now():%Y%m%d_%H%M%S}"
dest.mkdir(parents=True, exist_ok=True)
print(f"[백업 시작] {SRC} -> {dest}")
for src in sorted(p for p in SRC.glob("*") if p.is_file()):
    shutil.copy2(src, dest / src.name)         # 수정 시각까지 함께 복사
    mark = "일치" if sha256(src) == sha256(dest / src.name) else "불일치"
    print(f"  {src.name:<20}{src.stat().st_size:>10,} bytes  체크섬 {mark}")
print("[보관 정책 적용]")
gens = sorted(p for p in ROOT.iterdir() if p.is_dir())
for old in gens[:-KEEP]:
    shutil.rmtree(old)
    print(f"  [삭제] 오래된 백업 {old.name}")
print(f"현재 보관 중인 백업 {min(len(gens), KEEP)}개")
