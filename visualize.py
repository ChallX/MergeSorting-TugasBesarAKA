import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/benchmark_results.csv")

for case in df["case"].unique():
    data = df[df["case"] == case]

    plt.figure(figsize=(10, 5))

    plt.plot(data["dataset_size"], data["iterative_avg_ms"],
             marker="o", label="Iterative")

    plt.plot(data["dataset_size"], data["recursive_avg_ms"],
             marker="o", label="Recursive")

    plt.title(f"Binary Search - {case}")
    plt.xlabel("Dataset Size")
    plt.ylabel("Execution Time (ms)")
    plt.legend()
    plt.grid(True)

    plt.savefig(f"results/{case.lower().replace(' ', '_')}.png")
    plt.show()

print("Grafik berhasil dibuat!")