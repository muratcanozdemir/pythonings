"""This Fibonacci function recomputes the same values millions of times.

Memoize it with `functools.cache`, keeping it recursive.
https://docs.python.org/3/library/functools.html#functools.cache
"""


def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
