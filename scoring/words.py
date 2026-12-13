"""Word functions from Ch05/scrabble_scores.py and Ch05/frequencies.py."""

from collections.abc import Hashable, Iterable
from functools import reduce


def score_word(word: str) -> int:
    """Return the Scrabble-style score of one word. Upper and lower case score the same."""
    points = 0
    for char in word.lower():
        if char == "z":
            points += 10
        elif char in ("f", "h", "j", "k", "v", "w"):
            points += 5
        elif char in ("b", "c", "m", "p"):
            points += 3
        else:
            points += 1
    return points


def total_score(words: Iterable[str]) -> int:
    """Add up the scores of many words with map and reduce, as the book does."""
    return reduce(lambda acc, nxt: acc + nxt, map(score_word, words), 0)


def frequencies(xs: Iterable[Hashable]) -> dict[Hashable, int]:
    """Count how many times each item appears."""

    def make_counts(acc: dict[Hashable, int], nxt: Hashable) -> dict[Hashable, int]:
        acc[nxt] = acc.get(nxt, 0) + 1
        return acc

    return reduce(make_counts, xs, {})
