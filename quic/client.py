
import asyncio
import ssl
import struct
import time
import argparse
from pathlib import Path

from aioquic.asyncio import connect
from aioquic.quic.configuration import QuicConfiguration

parser = argparse.ArgumentParser()
parser.add_argument("--host", default="127.0.0.1")
args = parser.parse_args()

HOST = args.host
PORT = 4433

FILE_PATH = (
    Path(__file__).resolve().parent.parent
    / "test_files"
    / "test_10MB.bin"
)


async def main():
    if not FILE_PATH.exists():
        print("테스트 파일이 없습니다.")
        print("먼저 python generate_test_files.py 실행")
        return

    file_size = FILE_PATH.stat().st_size

    configuration = QuicConfiguration(
        is_client=True,
        alpn_protocols=["file-transfer"],
    )

    # 로컬 테스트용 자체 서명 인증서이므로
    # 이번 실습에서만 인증서 검증을 비활성화
    configuration.verify_mode = ssl.CERT_NONE

    start = time.perf_counter()

    async with connect(
        HOST,
        PORT,
        configuration=configuration,
    ) as client:
        reader, writer = await client.create_stream()

        # 파일 크기를 먼저 8바이트로 전송
        writer.write(struct.pack("!Q", file_size))

        # 파일 내용을 64KB씩 전송
        with open(FILE_PATH, "rb") as file:
            while True:
                chunk = file.read(65536)
                if not chunk:
                    break

                writer.write(chunk)
                await writer.drain()

        writer.write_eof()

        # 서버의 수신 완료 응답 확인
        response = await reader.read(2)

        if response != b"OK":
            raise RuntimeError("서버의 수신 완료 응답이 없습니다.")

    elapsed = time.perf_counter() - start
    speed = (file_size / (1024 * 1024)) / elapsed

    print("QUIC 파일 전송 완료!")
    print(f"파일 크기: {file_size} bytes")
    print(f"전송 시간: {elapsed:.4f}초")
    print(f"평균 전송 속도: {speed:.2f} MiB/s")


if __name__ == "__main__":
    asyncio.run(main())
