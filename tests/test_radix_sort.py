import random
import pytest

from algorithms.radix_sort import (
    radix_sort,
    msd_radix_sort,
    _counting_sort,
)


ALGORITHMS = [radix_sort, msd_radix_sort]
BASES = [2, 10, 16, 256, 1024]

DATASETS = [
    [],
    [7],
    [0],
    [0, 0, 0],
    [5, 5, 5, 5],
    [5, 0, 3, 5, 0, 2, 3],
    [170, 45, 75, 90, 802, 24, 2, 66],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [999999999, 123456789, 0, 500000000, 1],
]


@pytest.mark.parametrize("algorithm", ALGORITHMS)
@pytest.mark.parametrize("base", BASES)
@pytest.mark.parametrize("data", DATASETS)
def test_sorting_correctness(algorithm, base, data):
    original = data.copy()

    result = algorithm(data, base)

    assert result == sorted(original)
    assert data == original
    assert result is not data


@pytest.mark.parametrize("algorithm", ALGORITHMS)
@pytest.mark.parametrize("base", BASES)
def test_random_dataset(algorithm, base):
    rng = random.Random(42)

    data = [
        rng.randint(0, 999999999)
        for _ in range(1000)
    ]

    original = data.copy()

    assert algorithm(data, base) == sorted(original)
    assert data == original


@pytest.mark.parametrize("algorithm", ALGORITHMS)
@pytest.mark.parametrize("base", [-1, 0, 1, 2.5, "10"])
def test_invalid_base(algorithm, base):
    with pytest.raises(ValueError):
        algorithm([3, 2, 1], base)


@pytest.mark.parametrize("algorithm", ALGORITHMS)
@pytest.mark.parametrize(
    "data",
    [
        [-1, 2, 3],
        [1, 2.5, 3],
        [1, "2", 3],
    ],
)
def test_invalid_input(algorithm, data):
    with pytest.raises(ValueError):
        algorithm(data)


def test_counting_sort_stability():
    data = [23, 11, 42, 31, 14]

    assert _counting_sort(data, 1, 10) == [
        11, 31, 42, 23, 14
    ]


def test_counting_sort_tens_digit():
    data = [23, 11, 42, 31, 14]

    assert _counting_sort(data, 10, 10) == [
        11, 14, 23, 31, 42
    ]
