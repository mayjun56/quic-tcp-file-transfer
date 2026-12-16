
import asyncio
import ssl
import struct
import time
import statistics
import argparse
from pathlib import Path

from aioquic.asyncio import connect
from aioquic.quic.configuration import QuicConfiguration

parser = argparse.ArgumentParser()
parser.add_argument("--host", default="127.0.0.1")
args = parser.parse_args()

HOST = args.host
PORT = 4433
REPEAT = 5

FILE_PATH = (
    Path(__file__).resolve().parent.parent
    / "test_files"
    / "test_10MB.bin"
)


async def transfer_file():
    configuration = QuicConfiguration(
        is_client=True,
        alpn_protocols=["file-transfer"],
    )

    # 로컬 실습 전용 설정
    configuration.verify_mode = ssl.CERT_NONE

    start = time.perf_counter()

    async with connect(
        HOST,
        PORT,
        configuration=configuration,
    ) as client:
        reader, writer = await client.create_stream()

        file_size = FILE_PATH.stat().st_size
        writer.write(struct.pack("!Q", file_size))

        with open(FILE_PATH, "rb") as file:
            while True:
                chunk = file.read(65536)
                if not chunk:
                    break

                writer.write(chunk)
                await writer.drain()

        writer.write_eof()

        response = await reader.read(2)
        if response != b"OK":
            raise RuntimeError("파일 수신 실패")

    return time.perf_counter() - start


async def main():
    if not FILE_PATH.exists():
        print("테스트 파일이 없습니다.")
        return

    times = []
    file_size_mib = FILE_PATH.stat().st_size / (1024 * 1024)

    print("===== QUIC 성능 측정 시작 =====")

    for i in range(REPEAT):
        elapsed = await transfer_file()
        times.append(elapsed)

        speed = file_size_mib / elapsed
        print(
            f"{i + 1}회차: "
            f"{elapsed:.4f}초 / {speed:.2f} MiB/s"
        )

    avg_time = statistics.mean(times)
    avg_speed = statistics.mean(
        file_size_mib / t for t in times
    )

    print("\n===== QUIC 측정 결과 =====")
    print(f"평균 전송 시간: {avg_time:.4f}초")
    print(f"평균 전송 속도: {avg_speed:.2f} MiB/s")


if __name__ == "__main__":
    asyncio.run(main())
