"""Closures capture variables, not values.

Every function returned by `make_multipliers` multiplies by the same number.
Make the i-th one multiply by i.
https://docs.python.org/3/faq/programming.html#why-do-lambdas-defined-in-a-loop-with-different-values-all-return-the-same-result
"""


def make_multipliers(n):
    return [lambda x: x * i for i in range(n)]
