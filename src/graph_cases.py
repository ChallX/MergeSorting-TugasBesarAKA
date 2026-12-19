import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results_cases.csv")

cases = df["Case"].unique()

for case in cases:
    case_data = df[df["Case"] == case]

    plt.figure(figsize=(10, 6))

    plt.plot(
        case_data["Input Size"],
        case_data["Iterative Time"] * 1000,
        marker="o",
        label="Merge Sort Iterative"
    )

    plt.plot(
        case_data["Input Size"],
        case_data["Recursive Time"] * 1000,
        marker="o",
        label="Merge Sort Recursive"
    )

    plt.xlabel("Input Size (n)")
    plt.ylabel("Execution Time (ms)")
    plt.title(f"Merge Sort Comparison - {case}")
    plt.legend()
    plt.grid(True)

    filename = case.replace(" ", "_").replace("(", "").replace(")", "")
    plt.savefig(f"{filename}.png", dpi=300)
    plt.show()
