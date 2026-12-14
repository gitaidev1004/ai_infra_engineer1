"""여러 로그 파일을 한곳에 모아 등급별로 집계하는 프로그램."""
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
LOG_DIR = Path(__file__).resolve().parent / "logs"
LEVELS = ("CRITICAL", "ERROR", "WARNING", "INFO")
LEVEL_RE = re.compile(r"\b(CRITICAL|ERROR|WARNING|INFO)\b")
def summarize():
    files, total, problems = [], Counter(), []
    for path in sorted(LOG_DIR.glob("*.log")):
        text = path.read_text(encoding="utf-8", errors="replace")
        lines = [ln for ln in text.splitlines() if ln.strip()]
        counter = Counter()
        for line in lines:
            found = LEVEL_RE.search(line)
            counter[found.group(1) if found else "OTHER"] += 1
        total.update(counter)
        problems += [ln for ln in lines if "ERROR" in ln or "CRITICAL" in ln]
        files.append({"name": path.name, "lines": len(lines), "counts": counter,
                      "size_kb": round(path.stat().st_size / 1024, 1)})
    return {"files": files, "total": total, "problems": problems[-3:][::-1]}
def main():
    r = summarize()
    print("=" * 58)
    print(f" 로그 수집 요약  {datetime.now():%Y-%m-%d %H:%M:%S}")
    print(f"{'파일':<22}{'크기(KB)':>9}{'줄 수':>7}{'ERR':>6}{'WARN':>6}")
    for f in r["files"]:
        bad = f["counts"]["ERROR"] + f["counts"]["CRITICAL"]
        print(f"{f['name']:<22}{f['size_kb']:>9}{f['lines']:>7}"
              f"{bad:>6}{f['counts']['WARNING']:>6}")
    print("  ".join(f"{lv} {r['total'][lv]}건" for lv in LEVELS))
    for line in r["problems"]:
        print("  " + (line[:66] + "…" if len(line) > 66 else line))
    print("=" * 58)
if __name__ == "__main__":
    main()
