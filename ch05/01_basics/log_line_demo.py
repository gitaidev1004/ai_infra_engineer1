"""같은 사건을 세 가지 형식으로 적어 보고 차이를 비교한다."""
import json
EVENT = {"ts": "2026-03-11T09:12:41", "level": "ERROR", "logger": "ai.infer",
         "model": "llm-7b", "req_id": "A317", "elapsed_ms": 4821,
         "msg": "추론 실패 - GPU 메모리 부족"}
print("[1] 텍스트 형식")                       # 사람이 읽기 좋은 한 줄
print(f'{EVENT["ts"]} {EVENT["level"]:<8} {EVENT["logger"]} {EVENT["msg"]}')
print("\n[2] 키=값 형식")                      # 이름=값 쌍을 늘어놓는다
print(" ".join(f"{k}={v}" for k, v in EVENT.items()))
print("\n[3] JSON 형식")                       # ensure_ascii=False 라야 한글이 남는다
line = json.dumps(EVENT, ensure_ascii=False)
print(line)
back = json.loads(line)                        # 다시 딕셔너리로 되돌릴 수 있다
print("\nJSON에서 바로 꺼낸 값 :", back["model"], back["elapsed_ms"], "ms")
