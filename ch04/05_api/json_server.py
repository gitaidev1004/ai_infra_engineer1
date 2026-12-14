"""FastAPI 없이 같은 운영 정보를 돌려주는 표준 라이브러리 API 서버."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import collector

class OpsHandler(BaseHTTPRequestHandler):

    def do_GET(self) -> None:
        if self.path == "/health":
            code, data = 200, {"status": "ok", "uptime_sec": collector.uptime_sec()}
        elif self.path == "/resource":
            code, data = 200, collector.read_all("/").model_dump()
        else:
            code, data = 404, {"detail": f"없는 경로이다: {self.path}"}
        body = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

print("운영 정보 서버 시작: http://127.0.0.1:8010/health")
ThreadingHTTPServer(("127.0.0.1", 8010), OpsHandler).serve_forever()
