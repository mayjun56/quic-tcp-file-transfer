import asyncio
import struct
import argparse
from pathlib import Path

from aioquic.asyncio import serve
from aioquic.asyncio.protocol import QuicConnectionProtocol
from aioquic.quic.configuration import QuicConfiguration
from aioquic.quic.events import StreamDataReceived

parser = argparse.ArgumentParser()
parser.add_argument("--host", default="127.0.0.1")
args = parser.parse_args()

HOST = args.host
PORT = 4433

SAVE_DIR = Path(__file__).parent / "received"
SAVE_DIR.mkdir(exist_ok=True)


class FileServerProtocol(QuicConnectionProtocol):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.transfers = {}

    def quic_event_received(self, event):
        if not isinstance(event, StreamDataReceived):
            return

        stream_id = event.stream_id

        if stream_id not in self.transfers:
            self.transfers[stream_id] = {
                "buffer": bytearray(),
                "size": None,
                "received": 0,
                "file": None,
            }

        transfer = self.transfers[stream_id]
        transfer["buffer"].extend(event.data)

        if transfer["size"] is None and len(transfer["buffer"]) >= 8:
            header = bytes(transfer["buffer"][:8])
            transfer["size"] = struct.unpack("!Q", header)[0]
            del transfer["buffer"][:8]

            transfer["file"] = open(
                SAVE_DIR / f"received_{stream_id}.bin", "wb"
            )

        if transfer["size"] is not None:
            remaining = transfer["size"] - transfer["received"]
            chunk = bytes(transfer["buffer"][:remaining])
            del transfer["buffer"][:len(chunk)]

            transfer["file"].write(chunk)
            transfer["received"] += len(chunk)

            if transfer["received"] == transfer["size"]:
                transfer["file"].close()

                self._quic.send_stream_data(
                    stream_id, b"OK", end_stream=True
                )
                self.transmit()

                print(
                    f"QUIC 파일 수신 완료: "
                    f"{transfer['received']} bytes"
                )

                del self.transfers[stream_id]


async def main():
    configuration = QuicConfiguration(
        is_client=False,
        alpn_protocols=["file-transfer"],
    )

    configuration.load_cert_chain(
        "quic/cert.pem",
        "quic/key.pem",
    )

    server = await serve(
        HOST,
        PORT,
        configuration=configuration,
        create_protocol=FileServerProtocol,
    )

    print(f"QUIC 서버 실행 중: {HOST}:{PORT}")

    try:
        await asyncio.Future()
    finally:
        server.close()


if __name__ == "__main__":
    asyncio.run(main())
