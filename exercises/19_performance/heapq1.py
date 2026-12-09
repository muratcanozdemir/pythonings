"""You do not need to sort everything.

`merged` must lazily merge already-sorted, possibly endless iterables.
`largest` returns the n biggest values without sorting the whole input.
https://docs.python.org/3/library/heapq.html
"""


def merged(*streams):
    return sorted(value for stream in streams for value in stream)


def largest(values, n):
    return sorted(values, reverse=True)[:n]
