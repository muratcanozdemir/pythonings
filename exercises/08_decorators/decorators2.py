"""A decorator that takes arguments.

Write `retry(times, exceptions)`. The decorated function is attempted up to
`times` times while it raises one of `exceptions`. Other exceptions propagate at
once, and so does the last failure.
https://docs.python.org/3/glossary.html#term-decorator
"""


def retry(times, exceptions=Exception):
    def decorator(function):
        return function  # TODO

    return decorator
