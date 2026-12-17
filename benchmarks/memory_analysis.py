import tracemalloc
import statistics


def measure_memory(algorithm, data, trials=5, **kwargs):
    """Measure peak memory allocation during sorting."""

    if trials < 1:
        raise ValueError("Trials must be at least 1")

    memory_usage = []
    expected = sorted(data)

    for _ in range(trials):

        input_data = data.copy()

        tracemalloc.start()

        try:
            result = algorithm(input_data, **kwargs)
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()

        if result != expected:
            raise ValueError("Algorithm failed correctness check")

        memory_usage.append(peak / (1024 ** 2))

        del result, input_data

    return {
        "algorithm": algorithm.__name__,
        "input_size": len(data),
        "trials": trials,
        "mean_peak_memory_mb": statistics.mean(memory_usage),
        "std_memory_mb": (
            statistics.stdev(memory_usage)
            if trials > 1 else 0.0
        ),
        "max_peak_memory_mb": max(memory_usage)
    }