"""
MEMBER 2: OPTIONAL COMPARISON ALGORITHM

PURPOSE:
Provide an additional comparison algorithm.

TASKS:
1. Implement Quick Sort.
2. Document the pivot selection strategy.
3. Analyze best, average, and worst-case complexity.
4. Investigate performance limitations.

REQUIREMENTS:
Follow the same function interface as Merge Sort.

PRIORITY:
Complete Merge Sort before beginning this implementation.
"""


def quick_sort(data: list[int]) -> list[int]:
   # Base case
    if len(data) <= 1:
        return data.copy()

    # Select the middle element as the pivot
    pivot = data[len(data) // 2]

    # Partition the list
    left = []
    middle = []
    right = []

    for value in data:
        if value < pivot:
            left.append(value)
        elif value == pivot:
            middle.append(value)
        else:
            right.append(value)

    # Recursively sort and combine
    return quick_sort(left) + middle + quick_sort(right)
