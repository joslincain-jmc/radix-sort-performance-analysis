"""
MEMBER 2: COMPARISON ALGORITHMS

PURPOSE:
Implement Merge Sort as a comparison algorithm.

REQUIRED TASKS:
1. Implement Merge Sort.
2. Explain the divide-and-conquer approach.
3. Analyze best, average, and worst-case complexity.
4. Analyze space complexity.
5. Verify algorithm correctness.

REQUIREMENTS:
- Accept a list of nonnegative integers.
- Return a new sorted list.
- Do not modify the original input.
- Do not include timing or printing.

TESTING:
Compare output against Python's sorted() function.

DEPENDENCIES:
The benchmarking framework will import this function.
"""


def merge_sort(data: list[int]) -> list[int]:

    # Base case
    if len(data) <= 1:
        return data.copy()

    # Divide list into two halves
    mid = len(data) // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])

    # Merge
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result
