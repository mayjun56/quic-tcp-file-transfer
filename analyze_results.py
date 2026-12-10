
import csv
from pathlib import Path
import matplotlib.pyplot as plt

# 실제 측정한 전송 시간 (초)
results = {
    "Normal": {
        "TCP": [0.0571, 0.0189, 0.0278, 0.0374, 0.0252],
        "QUIC": [2.1184, 1.8664, 1.8826, 3.8830, 2.4655]
    },
    "Lag 50ms": {
        "TCP": [14.9227, 15.1680, 14.8726, 14.5771, 14.7337],
        "QUIC": [15.7198, 15.9854, 14.7029, 15.4287, 13.3686]
    },
    "Drop 1%": {
        "TCP": [0.1180, 0.1385, 0.1413, 0.1412, 0.1181],
        "QUIC": [4.5338, 4.0898, 4.2411, 4.0909, 3.7336]
    },

    "Lag 100ms + Drop 1%": {
        "TCP": [
            16.3510,
            16.1649,
            16.6866,
            17.5316,
            16.0047
        ],
        "QUIC": [
            200.3535,
            223.0287,
            202.8671,
            216.3585,
            199.4666
        ]
    }

}

output_dir = Path(__file__).resolve().parent / "results"
output_dir.mkdir(exist_ok=True)

# 1. 전체 측정 데이터를 CSV로 저장
csv_file = output_dir / "all_benchmark_results.csv"

with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "environment", "protocol", "trial",
        "file_size_mib", "time_seconds", "speed_mib_s"
    ])

    for environment, protocols in results.items():
        for protocol, times in protocols.items():
            for i, t in enumerate(times, 1):
                writer.writerow([
                    environment, protocol, i, 10,
                    t, round(10 / t, 2)
                ])

# 2. 평균 전송 시간 계산
environments = list(results.keys())
tcp_avg = []
quic_avg = []

for env in environments:
    tcp_times = results[env]["TCP"]
    quic_times = results[env]["QUIC"]

    tcp_avg.append(sum(tcp_times) / len(tcp_times))
    quic_avg.append(sum(quic_times) / len(quic_times))

# 3. 환경별 평균 전송 시간 그래프
x = range(len(environments))
width = 0.35

plt.figure(figsize=(9, 5))

plt.bar(
    [i - width / 2 for i in x],
    tcp_avg, width, label="TCP"
)
plt.bar(
    [i + width / 2 for i in x],
    quic_avg, width, label="QUIC"
)

plt.xticks(list(x), environments)
plt.ylabel("Average Transfer Time (seconds)")
plt.title("TCP vs QUIC - Network Conditions")
plt.legend()
plt.tight_layout()

plt.savefig(
    output_dir / "network_comparison.png",
    dpi=200
)
plt.close()

# 4. 각 환경별 회차 비교 그래프
for env in environments:
    plt.figure(figsize=(8, 5))

    for protocol in ["TCP", "QUIC"]:
        times = results[env][protocol]
        plt.plot(
            range(1, len(times) + 1),
            times,
            marker="o",
            label=protocol
        )

    plt.xlabel("Trial")
    plt.ylabel("Transfer Time (seconds)")
    plt.title(f"TCP vs QUIC - {env}")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    filename = env.lower().replace(" ", "_").replace("%", "pct")
    plt.savefig(
        output_dir / f"{filename}_comparison.png",
        dpi=200
    )
    plt.close()

print("전체 성능 분석 완료!")
print("CSV 및 그래프가 results 폴더에 저장되었습니다.")

for env, tcp, quic in zip(environments, tcp_avg, quic_avg):
    print(f"{env}: TCP={tcp:.4f}s, QUIC={quic:.4f}s")
