def binary_search_upper_bound(arr, x):
    left = 0
    right = len(arr) - 1
    iterations = 0

    while left <= right:
        iterations += 1
        mid = (left + right) // 2

        if arr[mid] < x:
            left = mid + 1
        else:
            right = mid - 1

    if left < len(arr):
        upper_bound = arr[left]
    else:
        upper_bound = None

    return iterations, upper_bound


arr = [0.5, 1.5, 1.9, 2.8, 3.33, 4.0]

print(binary_search_upper_bound(arr, 1.4))
print(binary_search_upper_bound(arr, 0))
print(binary_search_upper_bound(arr, 10))
