import socket
import struct
import time
import statistics
import argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--host", default="127.0.0.1")
args = parser.parse_args()

HOST = args.host
PORT = 5001

FILE_PATH = Path(__file__).parent.parent / "test_files" / "test_10MB.bin"
REPEAT = 5

if not FILE_PATH.exists():
    print("테스트 파일이 없습니다.")
    print("먼저 python generate_test_files.py 를 실행하세요.")
    raise SystemExit(1)

file_size = FILE_PATH.stat().st_size
times = []
speeds = []

print("TCP 성능 측정 시작")

for i in range(REPEAT):
    start = time.perf_counter()

    with socket.create_connection((HOST, PORT)) as client:
        client.sendall(struct.pack("!Q", file_size))

        with open(FILE_PATH, "rb") as f:
            while True:
                data = f.read(65536)
                if not data:
                    break
                client.sendall(data)

        response = client.recv(2)

    if response != b"OK":
        raise RuntimeError("서버가 파일 수신을 확인하지 않았습니다.")

    elapsed = time.perf_counter() - start
    speed = (file_size / (1024 * 1024)) / elapsed

    times.append(elapsed)
    speeds.append(speed)

    print(f"{i + 1}회차: {elapsed:.4f}초 / {speed:.2f} MiB/s")

print("\n===== TCP 측정 결과 =====")
print(f"평균 전송 시간: {statistics.mean(times):.4f}초")
print(f"평균 전송 속도: {statistics.mean(speeds):.2f} MiB/s")
