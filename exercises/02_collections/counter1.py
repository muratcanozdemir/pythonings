"""Count things, then ask which are the most common.

Use `collections.Counter`. `top` must return the `n` most common items as
(item, count) pairs; items with equal counts keep their first-seen order.
https://docs.python.org/3/library/collections.html#collections.Counter
"""


def count_items(items):
    counts = {}
    for item in items:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
    return counts


def top(items, n):
    pass  # TODO
