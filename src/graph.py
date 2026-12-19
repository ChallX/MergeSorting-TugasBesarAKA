import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results_dataset.csv")

plt.figure(figsize=(10, 6))

plt.plot(
    df["Input Size"],
    df["Iterative Time"] * 1000,
    marker="o",
    label="Merge Sort Iterative"
)

plt.plot(
    df["Input Size"],
    df["Recursive Time"] * 1000,
    marker="o",
    label="Merge Sort Recursive"
)

plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (ms)")
plt.title("Merge Sort Iterative vs Recursive")
plt.legend()
plt.grid(True)

plt.savefig("merge_sort_comparison.png", dpi=300)
plt.show()
