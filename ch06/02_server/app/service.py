"""요청 문장을 분석하는 추론 담당 모듈(모형 대체용)."""
import time
KEYWORDS = {"좋": 1.0, "최고": 1.2, "추천": 0.8, "빠르": 0.6,
            "별로": -1.0, "최악": -1.2, "실망": -0.9, "느리": -0.6, "불편": -0.7}
MAX_LENGTH = 300
class InputTooLong(ValueError):
    """입력 문장이 허용 길이를 넘었을 때 쓰는 예외."""
def analyze(text):
    if len(text) > MAX_LENGTH:
        raise InputTooLong(f"문장은 {MAX_LENGTH}자까지만 처리한다.")
    started = time.perf_counter()
    hits = [w for w in KEYWORDS if w in text]
    score = round(sum(KEYWORDS[w] for w in hits), 2)
    return {"label": "긍정" if score > 0 else "부정" if score < 0 else "중립",
            "score": score, "matched": hits,
            "confidence": round(min(0.99, 0.5 + abs(score) * 0.2), 2),
            "took_ms": round((time.perf_counter() - started) * 1000, 2)}
if __name__ == "__main__":
    for s in ["응답이 빠르고 아주 좋아요", "화면이 느리고 불편해서 실망했다", "그냥 보통입니다"]:
        r = analyze(s)
        print(f"[{r['label']}] 점수 {r['score']:>5} 신뢰도 {r['confidence']}" f" 근거 {r['matched']}")
    try:
        analyze("가" * 301)
    except InputTooLong as exc:
        print("예외 처리 확인:", exc)
