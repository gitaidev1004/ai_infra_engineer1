"""PostgreSQL 연결과 요청 기록 저장을 담당하는 모듈."""
from config import settings
try:
    import psycopg
except ImportError:                  # 드라이버가 아직 없을 때
    psycopg = None
CREATE_SQL = """CREATE TABLE IF NOT EXISTS request_log (
    id BIGSERIAL PRIMARY KEY, created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    endpoint VARCHAR(80) NOT NULL, text_len INTEGER NOT NULL,
    label VARCHAR(10) NOT NULL, took_ms NUMERIC(8,2) NOT NULL);"""
INSERT_SQL = ("INSERT INTO request_log (endpoint, text_len, label, took_ms) "
              "VALUES (%s, %s, %s, %s) RETURNING id;")
def connect():
    if psycopg is None:
        raise RuntimeError("psycopg 드라이버가 설치되지 않았다.")
    return psycopg.connect(settings.dsn, connect_timeout=5)
def ping():
    try:
        with connect() as conn, conn.cursor() as cur:
            cur.execute(CREATE_SQL)
            cur.execute("SELECT version();")
            return {"connected": True, "version": cur.fetchone()[0].split(",")[0]}
    except Exception as exc:
        return {"connected": False, "error": str(exc).splitlines()[0]}
def save_request(endpoint, text_len, label, took_ms):
    try:
        with connect() as conn, conn.cursor() as cur:
            cur.execute(INSERT_SQL, (endpoint, text_len, label, took_ms))
            new_id = cur.fetchone()[0]
            conn.commit()
        return new_id
    except Exception:
        return None
if __name__ == "__main__":
    status = ping()
    print("접속 문자열 :", settings.dsn.replace(settings.db_password, "****"))
    print("연결 결과   :", "성공 / " + status["version"] if status["connected"]
          else "실패 / " + status["error"])
