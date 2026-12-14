"""FastAPI로 만드는 가장 작은 API 서버."""
from fastapi import FastAPI

app = FastAPI(title="첫 번째 운영 API")

@app.get("/ping")
def ping() -> dict:
    """살아 있는지 확인하는 가장 간단한 주소이다."""
    return {"ping": "pong"}

@app.get("/echo/{word}")
def echo(word: str, times: int = 1) -> dict:
    """주소에 넣은 단어를 times번 반복해 돌려준다."""
    return {"word": word, "times": times, "result": word * times}
