"""Three nested loops over the same range are a Cartesian product.

Rewrite `find_triples` with `itertools.product`, using a single comprehension.
https://docs.python.org/3/library/itertools.html#itertools.product
"""


def find_triples(n):
    """All (a, b, c) with a, b, c in 0..n and a + b + c == n."""
    result = []
    for a in range(n + 1):
        for b in range(n + 1):
            for c in range(n + 1):
                if a + b + c == n:
                    result.append((a, b, c))
    return result
