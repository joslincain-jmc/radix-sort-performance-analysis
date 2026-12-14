from benchmarks.benchmark import benchmark


def evaluate_bases(algorithm, data, bases, trials=5):
    """Evaluate Radix Sort performance across different bases."""

    results = []

    for base in bases:

        result = benchmark(
            algorithm,
            data,
            trials=trials,
            base=base
        )

        result["radix_base"] = base
        result["max_value"] = max(data, default=0)

        results.append(result)

    return results