import socket

# 1. TCP 클라이언트 소켓 생성
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. 서버에 연결
client.connect(("127.0.0.1", 5000))

print("서버 연결 성공!")

# 3. 서버에 메시지 전송
message = "안녕하세요! TCP 통신 테스트입니다."
client.sendall(message.encode("utf-8"))

print("메시지 전송 완료!")

# 4. 연결 종료
client.close()
