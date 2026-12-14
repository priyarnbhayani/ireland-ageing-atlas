"""Illustration of how missing place labels affect comparisons."""
from collections import Counter


def coverage(labels):
    counts = Counter((s or "").strip().casefold() for s in labels)
    n = sum(counts.values())
    unknown = counts.pop("", 0)
    return counts, (n - unknown) / n if n else None


if __name__ == "__main__":
    for region, labels in {"A": ["Town", "town", None, "Village"],
                           "B": ["Village", "Town", "Town", "Village"]}.items():
        counts, share = coverage(labels)
        print(region, dict(counts), "coverage", share)
    assert coverage(["Town", " town ", None]) == ({"town": 2}, 2/3)
    assert coverage([]) == ({}, None)
