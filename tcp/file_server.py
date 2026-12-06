
import socket
from pathlib import Path

# 받은 파일을 저장할 폴더
received_folder = Path(__file__).resolve().parent / "received"
received_folder.mkdir(exist_ok=True)

# TCP 서버 생성
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 주소와 포트 설정
server.bind(("127.0.0.1", 5001))

# 연결 대기
server.listen(1)

print("파일 수신 서버 시작")
print("클라이언트 연결 대기 중...")

client, address = server.accept()
print("클라이언트 연결 성공:", address)

# 받은 파일 저장
file_path = received_folder / "received.bin"

with open(file_path, "wb") as file:
    while True:
        data = client.recv(4096)

        if not data:
            break

        file.write(data)

print("파일 수신 완료!")
print("저장 위치:", file_path)

# 파일 저장이 끝났음을 클라이언트에 알림
client.sendall(b"OK")

client.close()
server.close()
