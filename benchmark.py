
import random
import time
import csv
from merge_sort import merge_sort_iterative, merge_sort_recursive

input_sizes = [100, 500, 1000, 5000, 10000, 20000, 40000]
repetitions = 5

results = []

for n in input_sizes:
    data = [random.randint(1, 100000) for _ in range(n)]

    iterative_times = []
    recursive_times = []

    for _ in range(repetitions):
        iterative_data = data.copy()

        start = time.perf_counter()
        merge_sort_iterative(iterative_data)
        end = time.perf_counter()

        iterative_times.append(end - start)

        recursive_data = data.copy()

        start = time.perf_counter()
        merge_sort_recursive(recursive_data)
        end = time.perf_counter()

        recursive_times.append(end - start)

    iterative_avg = sum(iterative_times) / repetitions
    recursive_avg = sum(recursive_times) / repetitions

    results.append([
        n,
        iterative_avg,
        recursive_avg
    ])

    print(f"n = {n}")
    print(f"Iterative: {iterative_avg:.6f} detik")
    print(f"Recursive: {recursive_avg:.6f} detik")
    print()

with open("results.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Input Size",
        "Iterative Time",
        "Recursive Time"
    ])

    writer.writerows(results)

print("Benchmark selesai. Hasil tersimpan di results.csv")
