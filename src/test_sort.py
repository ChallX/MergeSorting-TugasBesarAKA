import random
from merge_sort import merge_sort_iterative, merge_sort_recursive

test_cases = [
    [],
    [1],
    [5, 2, 8, 1, 3],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [4, 2, 4, 1, 2, 3],
    [random.randint(1, 1000) for _ in range(1000)]
]

for data in test_cases:
    expected = sorted(data)

    iterative_data = data.copy()
    recursive_data = data.copy()

    result_iterative = merge_sort_iterative(iterative_data)
    result_recursive = merge_sort_recursive(recursive_data)

    assert result_iterative == expected
    assert result_recursive == expected

print("Semua pengujian berhasil!")
