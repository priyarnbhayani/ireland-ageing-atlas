"""A small retrieval evaluation with fictional procurement clauses."""
from collections import Counter
import re


def terms(text):
    return Counter(re.findall(r"[a-z]+", text.lower()))


def rank(query, clauses):
    # This transparent baseline ranks by the number of matching words.
    def overlap(key):
        return sum((terms(query) & terms(clauses[key])).values())
    return sorted(clauses, key=lambda key: (-overlap(key), key))


if __name__ == "__main__":
    clauses = {
        "A": "The closing date for proposals is 15 May.",
        "B": "Submit a signed declaration of conflicts.",
        "C": "The closing time for proposals is noon UTC.",
        "D": "Questions must reach the buyer by 1 May.",
    }
    relevant = {"A", "C"}
    order = rank("closing date for proposals", clauses)
    for k in (1, 2, 3):
        hits = relevant.intersection(order[:k])
        print(k, order[:k], "precision", round(len(hits)/k, 2),
              "recall", round(len(hits)/len(relevant), 2))
    assert order[:2] == ["A", "C"]
    assert rank("anything", {}) == []
