"""Index juggling is a sign that an itertools function is missing.

Rewrite both functions without `range`, `len` or indexing, so that they accept
any iterable. Look at `pairwise` and `accumulate`.
https://docs.python.org/3/library/itertools.html
"""


def differences(values):
    """The step from each value to the next one."""
    return [values[i + 1] - values[i] for i in range(len(values) - 1)]


def running_max(values):
    """The largest value seen so far, at every position."""
    result = []
    for i in range(len(values)):
        result.append(max(values[: i + 1]))
    return result
