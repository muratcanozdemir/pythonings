"""Cut an iterable into chunks of `size`; the last chunk may be shorter.

`chunks` only works on sequences, because it slices. Make it work on any
iterable, such as a generator. The standard library has a function for this.
https://docs.python.org/3/library/itertools.html#itertools.batched
"""


def chunks(items, size):
    return [list(items[i : i + size]) for i in range(0, len(items), size)]
