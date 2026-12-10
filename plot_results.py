
import csv
from pathlib import Path
import matplotlib.pyplot as plt

RESULTS_DIR = Path(__file__).resolve().parent / "results"
CSV_FILE = RESULTS_DIR / "benchmark_results.csv"

if not CSV_FILE.exists():
    print("CSV 파일이 없습니다.")
    print("먼저 python save_results.py 를 실행하세요.")
    raise SystemExit(1)

data = {"TCP": [], "QUIC": []}

with open(CSV_FILE, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        protocol = row["protocol"]
        if protocol in data:
            data[protocol].append(
                float(row["elapsed_seconds"])
            )

if not data["TCP"] or not data["QUIC"]:
    raise ValueError("TCP 또는 QUIC 측정 데이터가 없습니다.")

# 평균 전송 시간 계산
protocols = ["TCP", "QUIC"]
avg_times = [
    sum(data[p]) / len(data[p])
    for p in protocols
]

# 그래프 1: 평균 전송 시간 비교
plt.figure(figsize=(8, 5))
plt.bar(protocols, avg_times, color=["steelblue", "orange"])
plt.ylabel("Average Transfer Time (seconds)")
plt.title("TCP vs QUIC - Average Transfer Time")

for i, value in enumerate(avg_times):
    plt.text(i, value, f"{value:.4f}s",
             ha="center", va="bottom")

plt.tight_layout()
plt.savefig(RESULTS_DIR / "average_time.png", dpi=200)
plt.close()

# 그래프 2: 회차별 전송 시간 비교
plt.figure(figsize=(8, 5))

for protocol in protocols:
    trials = list(range(1, len(data[protocol]) + 1))
    plt.plot(
        trials,
        data[protocol],
        marker="o",
        label=protocol
    )

plt.xlabel("Trial")
plt.ylabel("Transfer Time (seconds)")
plt.title("TCP vs QUIC - Transfer Time by Trial")
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(RESULTS_DIR / "trial_comparison.png", dpi=200)
plt.close()

print("그래프 생성 완료!")
print("results/average_time.png")
print("results/trial_comparison.png")
