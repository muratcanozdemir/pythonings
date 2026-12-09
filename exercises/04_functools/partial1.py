"""Specialise a general function without writing wrappers.

Define `square` and `cube` from `power` using `functools.partial`.
https://docs.python.org/3/library/functools.html#functools.partial
"""


def power(base, exponent):
    return base**exponent


def square(base):
    pass  # TODO: replace with a partial object


def cube(base):
    pass  # TODO: replace with a partial object
