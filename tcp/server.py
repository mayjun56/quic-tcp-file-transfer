import socket

# 1. TCP 서버 소켓 생성
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. 서버 주소와 포트 설정
server.bind(("127.0.0.1", 5000))

# 3. 클라이언트 연결 대기 준비
server.listen(1)

print("TCP 서버가 시작되었습니다.")
print("클라이언트 연결을 기다리는 중...")

# 4. 클라이언트가 접속할 때까지 대기
client, address = server.accept()

print("클라이언트 연결 성공:", address)

# 5. 클라이언트가 보낸 데이터 받기
data = client.recv(1024)

print("받은 메시지:", data.decode("utf-8"))

# 6. 연결 종료
client.close()
server.close()
