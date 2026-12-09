from itertools import product


def find_triples(n):
    """All (a, b, c) with a, b, c in 0..n and a + b + c == n."""
    return [triple for triple in product(range(n + 1), repeat=3) if sum(triple) == n]
