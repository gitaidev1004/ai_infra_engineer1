"""인증 로그를 읽어 실패 시도와 접속 성공을 요약한다."""
import re
from collections import Counter
from pathlib import Path

LOG = Path("/var/log/auth.log")
FAIL = re.compile(r"Failed password for .*? from (\S+)")
OKAY = re.compile(r"Accepted publickey for (\S+) from (\S+)")

def scan(path: Path) -> tuple[Counter, Counter]:
    """로그를 한 줄씩 읽어 실패와 성공을 각각 센다."""
    fails, oks = Counter(), Counter()
    for line in path.open(encoding="utf-8", errors="ignore"):
        if hit := FAIL.search(line):
            fails[hit.group(1)] += 1
        elif hit := OKAY.search(line):
            oks[f"{hit.group(1)}@{hit.group(2)}"] += 1
    return fails, oks

if __name__ == "__main__":
    fails, oks = scan(LOG) if LOG.exists() else (Counter(), Counter())
    print(f"[실패 시도] 서로 다른 출발지 {len(fails)}곳")
    for src, cnt in fails.most_common(3):
        print(f"  {src:<18} {cnt}회")
    print(f"[접속 성공] {sum(oks.values())}건")
    for who, cnt in oks.most_common(3):
        print(f"  {who:<28} {cnt}회")
