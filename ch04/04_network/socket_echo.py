"""socket으로 아주 작은 서버와 클라이언트를 만들어 보는 프로그램."""
import socket
import threading
import time

HOST, PORT = "127.0.0.1", 9099

def server_once() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((HOST, PORT))          # 주소와 포트를 차지한다
        srv.listen(1)                   # 대기 줄을 만든다
        conn, addr = srv.accept()       # 접속이 올 때까지 기다린다
        with conn:
            data = conn.recv(1024)      # 최대 1024바이트를 받는다
            print(f"[서버] {addr[0]}:{addr[1]} → {data.decode()}")
            conn.sendall(b"PONG: " + data)

threading.Thread(target=server_once, daemon=True).start()
time.sleep(0.3)                         # 서버가 준비될 시간을 준다
with socket.create_connection((HOST, PORT), timeout=3) as cli:
    cli.sendall("PING".encode())
    print("[클라이언트]", cli.recv(1024).decode())
