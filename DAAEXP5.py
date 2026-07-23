import random

# Pairwise Min-Max Algorithm
def min_max_pairwise(arr):
    comparisons = 0
    n = len(arr)

    # Initialize
    if arr[0] < arr[1]:
        minimum = arr[0]
        maximum = arr[1]
    else:
        minimum = arr[1]
        maximum = arr[0]
    comparisons += 1

    # Process elements in pairs
    for i in range(2, n, 2):
        comparisons += 1
        if arr[i] < arr[i + 1]:
            small = arr[i]
            large = arr[i + 1]
        else:
            small = arr[i + 1]
            large = arr[i]

        comparisons += 1
        if small < minimum:
            minimum = small

        comparisons += 1
        if large > maximum:
            maximum = large

    return minimum, maximum, comparisons


# Naive Method
def min_max_naive(arr):
    minimum = maximum = arr[0]
    comparisons = 0

    for x in arr[1:]:
        comparisons += 1
        if x < minimum:
            minimum = x

        comparisons += 1
        if x > maximum:
            maximum = x

    return minimum, maximum, comparisons


# Example
arr = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]

mn, mx, dc = min_max_pairwise(arr)
_, _, naive = min_max_naive(arr)

print("Array:", arr)
print("Min:", mn, "Max:", mx)
print("D&C Comparisons:", dc)
print("Naive Comparisons:", naive)

print("\n{:>8} {:>12} {:>14} {:>16}".format(
    "Size", "DC Comps", "Naive Comps", "Formula"))
print("-" * 56)

for size in [10, 100, 1000, 10000]:
    arr = [random.randint(1, 10000) for _ in range(size)]

    _, _, dc = min_max_pairwise(arr)
    _, _, naive = min_max_naive(arr)

    formula = (3 * size) // 2 - 2

    print("{:>8} {:>12} {:>14} {:>16}".format(
        size, dc, naive, formula))
