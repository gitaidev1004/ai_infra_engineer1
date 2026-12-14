"""설치된 파이썬 3.13 환경을 점검하는 프로그램."""
import sys
import sysconfig

v = sys.version_info
print(f"버전        : {v.major}.{v.minor}.{v.micro} ({v.releaselevel})")
print(f"실행 파일   : {sys.executable}")
print(f"패키지 위치 : {sysconfig.get_path('purelib')}")
if v >= (3, 13):
    print("[정상] 3.13 이상이므로 실습을 진행할 수 있다.")
else:
    print("[주의] 3.13 미만이다. 파이썬을 다시 설치해야 한다.")
