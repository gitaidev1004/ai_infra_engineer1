"""메모리와 스왑 사용량을 수집해 판정까지 하는 프로그램."""
import psutil

WARN = 85.0

def judge(percent: float) -> str:
    if percent >= WARN:
        return "경고"
    return "주의" if percent >= WARN - 20 else "정상"

mem, swap = psutil.virtual_memory(), psutil.swap_memory()
print(f"전체 메모리 : {mem.total / 1024 ** 3:8.2f} GB")
print(f"사용 가능   : {mem.available / 1024 ** 3:8.2f} GB")
print(f"사용률      : {mem.percent:8.1f} %   [{judge(mem.percent)}]")
print(f"스왑 사용률 : {swap.percent:8.1f} %   [{judge(swap.percent)}]"
      if swap.total else "스왑        : 설정되어 있지 않다.")
