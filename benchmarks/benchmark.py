"""
MEMBER 4: COMPUTATIONAL PERFORMANCE ANALYSIS

PURPOSE:
Provide a standardized benchmarking framework.

REQUIRED TASKS:
1. Measure algorithm execution time.
2. Perform repeated experimental trials.
3. Verify algorithm correctness.
4. Calculate summary statistics.
5. Compare algorithm scalability.
6. Export experimental results.

EXPERIMENTAL REQUIREMENTS:
- Use equivalent inputs for every algorithm.
- Use consistent experimental conditions.
- Exclude dataset generation from runtime measurements.
- Perform correctness checks outside the timed section.
- Document hardware and software environments.

DEPENDENCIES:
- algorithms/radix_sort.py
- algorithms/merge_sort.py
- algorithms/quick_sort.py (optional)
- data/generate_data.py
"""


import time
import statistics


def benchmark(algorithm, data, trials=5, **kwargs):

    if trials < 1:
        raise ValueError("Number of trials must be at least 1")

    runtimes = []

    # Generate the expected sorted output for correctness checks
    expected = sorted(data)

    # Perform repeated trials
    for _ in range(trials):

        # Create an identical copy for each trial
        input_data = data.copy()

        # Measure algorithm execution time
        start = time.perf_counter()

        result = algorithm(input_data, **kwargs)

        end = time.perf_counter()

        # Verify correctness outside the timed section
        if result != expected:
            raise ValueError("Algorithm failed correctness check")

        # Store execution time
        runtimes.append(end - start)

    # Calculate summary statistics
    return {
        "algorithm": algorithm.__name__,
        "input_size": len(data),
        "trials": trials,
        "mean_runtime": statistics.mean(runtimes),
        "std_runtime": statistics.stdev(runtimes) if trials > 1 else 0.0,
        "min_runtime": min(runtimes),
        "max_runtime": max(runtimes),
        "runtimes": runtimes,
        "correct": True
    }