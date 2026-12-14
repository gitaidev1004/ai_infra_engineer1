"""Pydantic 모델이 데이터를 어떻게 검사하는지 확인하는 프로그램."""
from pydantic import ValidationError

from models import HealthOut, ResourceOut

print("기본값   :", HealthOut().model_dump_json())
ok = ResourceOut(host="srv", cpu="37.5", memory=48, disk=61)
print("자동 변환:", ok.cpu, type(ok.cpu).__name__)
try:
    ResourceOut(host="srv", cpu=140, memory="많이", disk=61)
except ValidationError as err:
    for item in err.errors():
        print(f"  거부 {item['loc'][0]}: {item['msg']}")
