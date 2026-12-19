
import pandas as pd
import random
import time
import csv
import statistics

from merge_sort import merge_sort_iterative, merge_sort_recursive

df = pd.read_excel("amazon_delivery_cleaned.xlsx")

data = df["delivery_time"].dropna().tolist()

input_sizes = [100, 500, 1000, 5000, 10000, 20000, 40000, len(data)]
input_sizes = sorted(set(input_sizes))

repetitions = 5

results = []

for n in input_sizes:
    random_data = random.sample(data, n)

    test_cases = {
        "Best Case (Sorted)": sorted(random_data),
        "Average Case (Random)": random_data.copy(),
        "Worst Case (Reverse Sorted)": sorted(random_data, reverse=True)
    }

    for case_name, test_data in test_cases.items():
        iterative_times = []
        recursive_times = []

        for _ in range(repetitions):
            iterative_data = test_data.copy()

            start = time.perf_counter()
            merge_sort_iterative(iterative_data)
            end = time.perf_counter()

            iterative_times.append(end - start)

            recursive_data = test_data.copy()

            start = time.perf_counter()
            merge_sort_recursive(recursive_data)
            end = time.perf_counter()

            recursive_times.append(end - start)

        iterative_median = statistics.median(iterative_times)
        recursive_median = statistics.median(recursive_times)

        results.append([
            case_name,
            n,
            iterative_median,
            recursive_median
        ])

        print(f"Case: {case_name}")
        print(f"Input Size: {n}")
        print(f"Iterative: {iterative_median:.6f} detik")
        print(f"Recursive: {recursive_median:.6f} detik")
        print()

with open("results_cases.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Case",
        "Input Size",
        "Iterative Time",
        "Recursive Time"
    ])

    writer.writerows(results)

print("Benchmark Best, Average, Worst Case selesai!")
print("Hasil tersimpan di results_cases.csv")
