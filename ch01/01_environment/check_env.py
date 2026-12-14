"""현재 개발 환경 정보를 출력하는 프로그램."""
import sys
import platform


def main() -> None:
    """파이썬과 운영체제 정보를 화면에 출력한다."""
    print("=" * 40)
    print("개발 환경 확인")
    print("=" * 40)
    print("파이썬 버전 :", sys.version.split()[0])
    print("운영체제    :", platform.system(), platform.release())
    print("처리 구조   :", platform.machine())
    print("실행 파일   :", sys.executable)


if __name__ == "__main__":
    main()
