
"""
Member 3: Real-World Data Preprocessing

Prepares IPv4 routing records for sorting experiments.

Dataset: CAIDA Routeviews Prefix-to-AS Mappings
Source:
https://www.caida.org/catalog/datasets/routeviews-prefix2as/
"""

import gzip
import random
from ipaddress import IPv4Address, IPv4Network
from collections import defaultdict, deque


def ipv4_to_int(address: str) -> int:
    """Convert an IPv4 address into a nonnegative integer."""
    return int(IPv4Address(address.strip()))


def int_to_ipv4(value: int) -> str:
    """Convert an integer back into an IPv4 address."""
    return str(IPv4Address(value))


def load_dataset(file_path: str) -> tuple[list[dict], dict]:
    """Load and clean IPv4 routing records."""

    records = []
    total_rows = 0
    invalid_rows = 0

    # Support compressed and uncompressed dataset files.
    opener = gzip.open if str(file_path).endswith(".gz") else open

    with opener(file_path, "rt", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            total_rows += 1
            fields = line.split("\t")

            if len(fields) != 3:
                invalid_rows += 1
                continue

            address, prefix_length, autonomous_system = fields

            try:
                prefix_length = int(prefix_length)

                network = IPv4Network(
                    f"{address}/{prefix_length}",
                    strict=True
                )

                if not autonomous_system.strip():
                    raise ValueError("Missing AS value")

                records.append({
                    "ip_address": str(network.network_address),
                    "prefix_length": prefix_length,
                    "autonomous_system": autonomous_system,
                    "sort_key": ipv4_to_int(address)
                })

            except ValueError:
                invalid_rows += 1

    unique_keys = len({
        record["sort_key"] for record in records
    })

    statistics = {
        "total_rows": total_rows,
        "valid_rows": len(records),
        "invalid_rows": invalid_rows,
        "unique_keys": unique_keys,
        "duplicate_keys": len(records) - unique_keys
    }

    return records, statistics


def extract_sort_keys(records: list[dict]) -> list[int]:
    """Extract integer keys for the sorting algorithms."""
    return [record["sort_key"] for record in records]


def sample_records(
    records: list[dict],
    size: int,
    seed: int = 42
) -> list[dict]:
    """Select a reproducible random sample of records."""

    if size < 0 or size > len(records):
        raise ValueError("Invalid sample size.")

    rng = random.Random(seed)
    return rng.sample(records, size)


def reconstruct_records(
    records: list[dict],
    sorted_keys: list[int]
) -> list[dict]:
    """Restore complete records after sorting integer keys."""

    if len(records) != len(sorted_keys):
        raise ValueError("Record and key counts must match.")

    record_map = defaultdict(deque)

    # Preserve records that share the same IPv4 sorting key.
    for record in records:
        record_map[record["sort_key"]].append(record)

    sorted_records = []

    for key in sorted_keys:
        if not record_map[key]:
            raise ValueError("Sorted keys do not match records.")

        sorted_records.append(record_map[key].popleft())

    return sorted_records
