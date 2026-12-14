"""
MEMBER 1: RADIX SORT IMPLEMENTATION

PURPOSE:
Implement and explain LSD Radix Sort.

REQUIRED TASKS:
1. Implement LSD Radix Sort.
2. Support configurable radix bases.
3. Use a stable sorting method for each digit pass.
4. Handle empty lists, zeros, and duplicate values.
5. Analyze time and space complexity.
6. Explain algorithm correctness.

REQUIREMENTS:
- Accept nonnegative integers.
- Return a new sorted list.
- Do not modify the original input.
- Do not include timing or printing in the function.

TESTING:
Compare output against Python's sorted() function.

DEPENDENCIES:
The benchmarking framework will import this function.

OPTIONAL:
Implement MSD Radix Sort if time permits.
"""

def _counting_sort(data: list[int], exp: int, base: int) -> list[int]:
    """Perform a stable Counting Sort on a specific digit."""

    n = len(data)
    output = [0] * n
    count = [0] * base

    # Count the frequency of each digit
    for number in data:
        digit = (number // exp) % base
        count[digit] += 1

    # Calculate cumulative counts
    for i in range(1, base):
        count[i] += count[i - 1]

    # Build the output array in reverse order for stability
    for i in range(n - 1, -1, -1):
        number = data[i]
        digit = (number // exp) % base
        output[count[digit] - 1] = number
        count[digit] -= 1

    return output

def radix_sort(data: list[int], base: int = 10) -> list[int]:
    """Sort nonnegative integers using LSD Radix Sort."""

    # Validate the radix base
    if not isinstance(base, int) or base < 2:
        raise ValueError("Base must be an integer greater than or equal to 2.")

    # Validate the input
    for number in data:
        if not isinstance(number, int) or number < 0:
            raise ValueError("Input must contain nonnegative integers.")

    # Create a copy to preserve the original input
    result = data.copy()

    # Handle empty lists
    if not result:
        return result

    # Find the maximum value to determine the number of passes
    max_value = max(result)

    # Start with the least significant digit
    exp = 1

    # Process each digit from least to most significant
    while max_value // exp > 0:
        result = _counting_sort(result, exp, base)
        exp *= base

    return result