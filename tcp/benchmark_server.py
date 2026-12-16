import socket
import struct
import argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--host", default="127.0.0.1")
args = parser.parse_args()

HOST = args.host
PORT = 5001

SAVE_DIR = Path(__file__).parent / "received"
SAVE_DIR.mkdir(exist_ok=True)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()

    print("TCP 벤치마크 서버 실행 중...")

    while True:
        conn, addr = server.accept()

        with conn:
            print(f"클라이언트 연결: {addr}")

            header = conn.recv(8, socket.MSG_WAITALL) if hasattr(socket, "MSG_WAITALL") else b""

            if len(header) != 8:
                # Windows에서도 정확히 8바이트를 읽도록 처리
                while len(header) < 8:
                    chunk = conn.recv(8 - len(header))
                    if not chunk:
                        break
                    header += chunk

            if len(header) != 8:
                continue

            file_size = struct.unpack("!Q", header)[0]
            received = 0

            with open(SAVE_DIR / "benchmark_received.bin", "wb") as f:
                while received < file_size:
                    data = conn.recv(min(65536, file_size - received))
                    if not data:
                        break
                    f.write(data)
                    received += len(data)

            if received == file_size:
                conn.sendall(b"OK")
                print(f"수신 완료: {received} bytes")
            else:
                print("파일 수신 실패")
