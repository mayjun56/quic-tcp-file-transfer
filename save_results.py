
import csv
from pathlib import Path

tcp_times = [0.0571, 0.0189, 0.0278, 0.0374, 0.0252]
quic_times = [2.1184, 1.8664, 1.8826, 3.8830, 2.4655]

file_size_mib = 10

output_dir = Path("results")
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "benchmark_results.csv"

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "protocol",
        "trial",
        "file_size_mib",
        "elapsed_seconds",
        "speed_mib_s"
    ])

    for protocol, times in [
        ("TCP", tcp_times),
        ("QUIC", quic_times)
    ]:
        for i, elapsed in enumerate(times, start=1):
            speed = file_size_mib / elapsed

            writer.writerow([
                protocol,
                i,
                file_size_mib,
                elapsed,
                round(speed, 2)
            ])

print(f"측정 결과 저장 완료: {output_file}")
