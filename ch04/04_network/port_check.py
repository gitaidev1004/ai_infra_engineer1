"""IP와 포트가 열려 있는지 확인하는 프로그램."""
import socket
import time

TARGETS = [("127.0.0.1", 8000, "운영 API"), ("127.0.0.1", 22, "SSH"),
           ("127.0.0.1", 80, "HTTP"), ("8.8.8.8", 53, "외부 DNS")]

print("localhost 주소 :", socket.gethostbyname("localhost"))
for host, port, name in TARGETS:
    started = time.perf_counter()
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1.0)
        opened = sock.connect_ex((host, port)) == 0   # 0이면 연결 성공
    spent = (time.perf_counter() - started) * 1000
    print(f"  {name:<10}{host:<12}{port:>6}  "
          f"{'열림' if opened else '닫힘'}{spent:>9.1f} ms")
