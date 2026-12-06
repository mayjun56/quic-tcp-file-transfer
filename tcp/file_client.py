
import socket
import time
from pathlib import Path

# 전송할 파일 경로
file_path = Path(__file__).resolve().parent.parent / "test_files" / "test_10MB.bin"

# 파일 크기 확인 (바이트)
file_size = file_path.stat().st_size

# TCP 클라이언트 생성
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 서버 연결
client.connect(("127.0.0.1", 5001))

print("서버 연결 성공!")
print(f"파일 크기: {file_size} bytes")

# 전송 시작 시간 기록
start_time = time.perf_counter()

# 파일 전송
with open(file_path, "rb") as file:
    while True:
        data = file.read(4096)

        if not data:
            break

        client.sendall(data)

# 전송 완료를 알리고 서버의 수신 완료 확인
client.shutdown(socket.SHUT_WR)

ack = client.recv(2)

# 완료 확인 메시지를 받은 시점 기록
end_time = time.perf_counter()

client.close()

if ack != b"OK":
    raise RuntimeError("서버의 수신 완료 확인에 실패했습니다.")

# 전송 시간 계산
elapsed_time = end_time - start_time

# 전송 속도 계산
speed = (file_size / (1024 * 1024)) / elapsed_time

print("파일 전송 완료!")
print(f"전송 시간: {elapsed_time:.4f}초")
print(f"평균 전송 속도: {speed:.4f} MB/s")
