"""Type hints, checked for real.

The check runs `mypy --strict` on this file. Add annotations until it is clean,
without using `Any`. `index_by_length` accepts any iterable of strings.
https://docs.python.org/3/library/typing.html
"""


def index_by_length(words):
    index = {}
    for word in words:
        index.setdefault(len(word), []).append(word)
    return index


def longest(words):
    index = index_by_length(words)
    if not index:
        return None
    return index[max(index)][0]
