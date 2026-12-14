"""Affiliation counting on fictional papers. No network or data files required."""
from collections import Counter
from fractions import Fraction


def compare(records):
    papers = {}
    for paper_id, country in records:
        if country.strip():
            papers.setdefault(paper_id, set()).add(country.strip())
    full, fractional = Counter(), Counter()
    for countries in papers.values():
        for country in countries:
            full[country] += 1
            fractional[country] += Fraction(1, len(countries))
    return full, fractional


if __name__ == "__main__":
    sample = [("A", "Ireland"), ("A", "Ireland"), ("A", "Japan"),
              ("B", "Ireland"), ("C", "Japan"), ("C", "Singapore")]
    counts, shares = compare(sample)
    assert counts == {"Ireland": 2, "Japan": 2, "Singapore": 1}
    assert sum(shares.values()) == 3 and shares["Ireland"] == Fraction(3, 2)
    assert compare([]) == ({}, {})
    for country in sorted(counts):
        print(country, counts[country], float(shares[country]))
