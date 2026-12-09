from itertools import accumulate, pairwise


def differences(values):
    """The step from each value to the next one."""
    return [after - before for before, after in pairwise(values)]


def running_max(values):
    """The largest value seen so far, at every position."""
    return list(accumulate(values, max))
