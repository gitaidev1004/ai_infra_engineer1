"""이 책의 실습용 폴더 구조를 한 번에 만드는 프로그램."""
from pathlib import Path

# 만들 폴더와 설명을 함께 적어 둔다.
CHAPTERS = {
    "ch01": "개발 환경 확인과 프로젝트 초기화",
    "ch02": "리눅스 서버 운영 실습",
    "ch03": "네트워크와 보안 실습",
    "ch04": "파이썬 운영 자동화",
    "ch05": "로그 수집과 분석",
    "ch06": "인프라 설계 실습",
}


def create_folders(base: Path) -> None:
    """base 아래에 장별 폴더와 설명 파일을 만든다."""
    for name, desc in CHAPTERS.items():
        folder = base / name
        folder.mkdir(parents=True, exist_ok=True)
        readme = folder / "README.md"
        if not readme.exists():
            readme.write_text(f"# {name}\n\n{desc}\n", encoding="utf-8")
        print(f"[생성] {folder}")


def main() -> None:
    base = Path.cwd()
    print(f"기준 폴더: {base}")
    create_folders(base)
    print("폴더 구성이 끝났습니다.")


if __name__ == "__main__":
    main()
