"""
MEMBER 3: SYNTHETIC DATA GENERATION

PURPOSE:
Generate controlled datasets for algorithm experiments.

REQUIRED TASKS:
1. Generate random integer datasets.
2. Support different dataset sizes.
3. Support different integer ranges.
4. Support multiple data distributions.
5. Ensure reproducibility using random seeds.

PROPOSED DISTRIBUTIONS:
- Random
- Sorted
- Reverse sorted
- Many duplicates

OUTPUT:
A list of nonnegative integers.

DEPENDENCIES:
The benchmarking framework will use this function
to generate experimental inputs.

NOTE:
Coordinate experimental configurations with Member 4.
"""


def generate_data(
    size: int,
    max_value: int,
    distribution: str = "random",
    seed: int = 42
) -> list[int]:
    # TODO: Implement dataset generation
    raise NotImplementedError