def merge(arr, temp, left, mid, right):
    i = left
    j = mid
    k = left

    while i < mid and j < right:
        if arr[i] <= arr[j]:
            temp[k] = arr[i]
            i += 1
        else:
            temp[k] = arr[j]
            j += 1
        k += 1

    while i < mid:
        temp[k] = arr[i]
        i += 1
        k += 1

    while j < right:
        temp[k] = arr[j]
        j += 1
        k += 1

    for k in range(left, right):
        arr[k] = temp[k]


def merge_sort_iterative(arr):
    n = len(arr)
    temp = arr.copy()
    width = 1

    while width < n:
        left = 0

        while left < n:
            mid = min(left + width, n)
            right = min(left + 2 * width, n)

            if mid < right:
                merge(arr, temp, left, mid, right)

            left += 2 * width

        width *= 2

    return arr


def merge_sort_recursive(arr):
    n = len(arr)
    temp = arr.copy()

    def divide(left, right):
        if right - left <= 1:
            return

        mid = (left + right) // 2

        divide(left, mid)
        divide(mid, right)

        merge(arr, temp, left, mid, right)

    divide(0, n)

    return arr
