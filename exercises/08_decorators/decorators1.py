"""A timing decorator.

`timeit` must print a line such as `slow_double took 0.0101s` after each call,
return the function's result, and keep the function's name and docstring.
https://docs.python.org/3/library/functools.html#functools.wraps
"""

import time


def timeit(function):
    # TODO: wrap `function`
    return function


@timeit
def slow_double(x):
    """Double x, slowly."""
    time.sleep(0.01)
    return x * 2
