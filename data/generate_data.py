
"""
Member 3: Synthetic Dataset Generation

Generates reproducible datasets for evaluating the
correctness, performance, and scalability of sorting
algorithms under different input conditions.
"""

import random


def generate_data(
    size: int,
    max_value: int,
    distribution: str = "random",
    seed: int = 42
) -> list[int]:
    """
    Generate a dataset of nonnegative integers.

    Parameters:
        size: Number of integers to generate.
        max_value: Inclusive upper bound for integers.
        distribution: Random, sorted, reverse, or duplicates.
        seed: Random seed used for reproducibility.

    Returns:
        A list of nonnegative integers.

    Raises:
        ValueError: If an input parameter is invalid.
    """

    # Validate input parameters.
    if not isinstance(size, int) or size < 0:
        raise ValueError("Size must be a nonnegative integer.")

    if not isinstance(max_value, int) or max_value < 0:
        raise ValueError("Max value must be a nonnegative integer.")

    valid_distributions = {
        "random", "sorted", "reverse", "duplicates"
    }

    if distribution not in valid_distributions:
        raise ValueError(
            "Distribution must be random, sorted, "
            "reverse, or duplicates."
        )

    # Use a local random generator for reproducible results.
    rng = random.Random(seed)

    # Handle empty datasets.
    if size == 0:
        return []

    # Generate datasets with frequent repeated values.
    if distribution == "duplicates":
        pool_size = min(10, max_value + 1, max(1, size // 10))
        pool = rng.sample(range(max_value + 1), pool_size)
        return [rng.choice(pool) for _ in range(size)]

    # Generate random integers within the specified range.
    data = [
        rng.randint(0, max_value)
        for _ in range(size)
    ]

    # Arrange the same values according to the distribution.
    if distribution == "sorted":
        data.sort()

    elif distribution == "reverse":
        data.sort(reverse=True)

    return data
