from collections import Counter


def words(lines):
    """Yield every word, lower-cased."""
    for line in lines:
        yield from line.lower().split()


def word_report(lines, n):
    return Counter(words(lines)).most_common(n)
