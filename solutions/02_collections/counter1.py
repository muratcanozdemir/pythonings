from collections import Counter


def count_items(items):
    return Counter(items)


def top(items, n):
    return Counter(items).most_common(n)
