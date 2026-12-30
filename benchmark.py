import pandas as pd
import time
import os
import random

from src.binary_search_iterative import binary_search_iterative
from src.binary_search_recursive import binary_search_recursive

df = pd.read_excel("dataset/FIFA23_official_data_cleaned_sorted.xlsx")
overall = df["overall"].tolist()

sizes = [100, 500, 1000, 2500, 5000, 7500, 10000, 15000, len(overall)]
repetitions = 1000
results = []

random.seed(42)

for size in sizes:
    arr = overall[:size]

    average_targets = random.sample(arr, k=100)

    worst_target = min(arr) - 1

    targets = {
        "Best Case": [arr[len(arr) // 2]],
        "Average Case": average_targets,
        "Worst Case": [worst_target]
    }

    for case, case_targets in targets.items():

        start = time.perf_counter_ns()

        for i in range(repetitions):
            for target in case_targets:
                binary_search_iterative(arr, target)

        iterative_avg = (
            (time.perf_counter_ns() - start)
            / repetitions
            / len(case_targets)
            / 1_000_000
        )

        start = time.perf_counter_ns()

        for i in range(repetitions):
            for target in case_targets:
                binary_search_recursive(arr, target, 0, len(arr) - 1)

        recursive_avg = (
            (time.perf_counter_ns() - start)
            / repetitions
            / len(case_targets)
            / 1_000_000
        )

        results.append({
            "dataset_size": size,
            "case": case,
            "target": str(case_targets),
            "iterative_avg_ms": iterative_avg,
            "recursive_avg_ms": recursive_avg
        })

        print(f"\nSize: {size} | Case: {case}")
        print(f"Iterative: {iterative_avg:.6f} ms")
        print(f"Recursive: {recursive_avg:.6f} ms")

os.makedirs("results", exist_ok=True)

pd.DataFrame(results).to_csv(
    "results/benchmark_results.csv",
    index=False
)

print("\nBenchmark selesai! Hasil disimpan di results/benchmark_results.csv")
