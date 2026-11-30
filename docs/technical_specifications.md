# Technical Specifications

## 1. Project Scope

This project investigates the computational performance of Radix Sort through implementation, real-world application, controlled experiments, and comparison with other sorting algorithms.

The primary focus is understanding how input characteristics and radix base selection affect computational efficiency.

## 2. Development Environment

- Programming language: Python 3.10 or newer
- Version control: Git and GitHub
- Development environment: VS Code, Jupyter Notebook, or Google Colab
- Dependencies: Listed in `requirements.txt`

Algorithm implementations should be written in Python files. Jupyter notebooks should be used for demonstrations, explanations, experiments, and analysis.

## 3. Standardized Function Interfaces

All team members must follow consistent function interfaces to ensure compatibility with the benchmarking framework.

### Radix Sort

```python
def radix_sort(data: list[int], base: int = 10) -> list[int]:
```

### Merge Sort

```python
def merge_sort(data: list[int]) -> list[int]:
```

### Quick Sort (Optional)

```python
def quick_sort(data: list[int]) -> list[int]:
```

### Synthetic Dataset Generation

```python
def generate_data(
    size: int,
    max_value: int,
    distribution: str = "random",
    seed: int = 42
) -> list[int]:
```

### Benchmarking

```python
def benchmark(algorithm, data, trials=5, **kwargs):
```

Any changes to these interfaces must be communicated to the team before implementation.

## 4. Algorithm Requirements

All sorting algorithms must:

- Accept a list of nonnegative integers.
- Sort values in ascending order.
- Return a new sorted list.
- Preserve duplicate values.
- Leave the original input unchanged.
- Handle empty lists and single-element lists.
- Handle zero correctly.
- Avoid printing inside sorting functions.
- Exclude internal timing measurements.

Radix Sort must additionally:

- Support configurable integer bases greater than or equal to 2.
- Use a stable sorting method during each digit pass.
- Document how digit extraction and counting are performed.

## 5. Dataset Requirements

### Real-World Dataset

**Status: TBD — Requires team approval**

The selected dataset should:

- Represent a meaningful real-world application.
- Contain numerical values or values that can be converted into nonnegative integers.
- Contain enough observations for meaningful performance testing.
- Have a documented and accessible source.
- Allow the team to explain why sorting is useful in the selected application.

Potential applications include:

- Network traffic and IPv4 addresses
- Security event timestamps
- Financial transactions
- Environmental sensor measurements
- Transportation records
- Inventory management

The preprocessing process must preserve the relationship between numerical sorting keys and their original records.

The interface for sorting complete records will be finalized after dataset selection.

### Synthetic Datasets

Synthetic datasets will be used to isolate variables and conduct controlled experiments.

Supported distributions:

| Distribution | Description |
|---|---|
| `random` | Randomly generated integers |
| `sorted` | Integers in ascending order |
| `reverse` | Integers in descending order |
| `duplicates` | Integers containing frequent repeated values |

Dataset generation should use reproducible random seeds. The `max_value` parameter represents the inclusive upper bound.

## 6. Proposed Experimental Configurations

The following configurations are proposed and may be adjusted based on computational resources, preliminary results, and project deadlines.

| Variable | Proposed Values |
|---|---|
| Dataset size | 1,000; 10,000; 100,000; 1,000,000 |
| Maximum integer length | 2, 4, 6, 9 decimal digits |
| Radix base | 2, 10, 16, 256, 1024 |
| Data distribution | Random, sorted, reverse, duplicates |
| Repeated trials | 5–10 |
| Default random seed | 42 |

Experiments should isolate individual variables when possible rather than automatically testing every possible combination.

## 7. Experimental Methodology

To ensure fair and reproducible comparisons:

- All algorithms must receive equivalent input datasets.
- Final benchmarks must use the same computational environment.
- Dataset generation and preprocessing must be excluded from sorting runtime measurements.
- Correctness verification must occur outside the timed section.
- Multiple trials must be conducted.
- Runtime variability should be documented.
- Hardware and software configurations must be recorded.
- Experimental results must be saved for further analysis.

Python's `time.perf_counter()` may be used for runtime measurements.

Python's built-in `sorted()` function should be used as a correctness reference and may also serve as an additional performance baseline.

## 8. Correctness Testing

All implemented sorting algorithms should be tested using:

- Empty lists
- Single-element lists
- Lists containing zero
- Duplicate values
- Already sorted lists
- Reverse-sorted lists
- Randomly generated lists
- Large integer values
- Different dataset sizes

Radix Sort must also be tested using multiple valid radix bases.

Each algorithm's output should match Python's `sorted()` output.

Tests should additionally verify that the original input remains unchanged.

## 9. Computational Analysis

The project should investigate:

- Theoretical time complexity
- Theoretical space complexity
- Best, average, and worst-case behavior
- Runtime scalability
- Effects of integer range
- Effects of data distribution
- Radix base optimization
- Theoretical versus experimental performance
- Algorithm advantages and limitations

Additional analysis, such as empirical memory measurements and mathematical performance modeling, may be included if time permits.

## 10. Coding Standards

- Use descriptive variable and function names.
- Follow consistent Python formatting conventions.
- Include comments explaining important logic.
- Document function parameters and return values.
- Avoid unnecessary dependencies.
- Avoid duplicating implementations across files.
- Remove unnecessary debugging statements.
- Communicate changes that affect other team members.

## 11. Definition of Completed Work

A component is considered complete when:

- Required functionality has been implemented.
- Correctness has been verified.
- Code is documented.
- Relevant computational analysis has been completed.
- Required explanations are included in the corresponding notebook.
- AI usage has been documented.
- Changes have been submitted through a GitHub pull request.

## 12. Pending Team Decisions

- Final real-world dataset
- Real-world sorting key
- Complete-record sorting interface
- Final experimental configurations
- Optional Quick Sort implementation
- Optional MSD Radix Sort implementation
- Optional empirical memory analysis
- Internal development deadlines

This document should be updated as the team finalizes decisions throughout the project.