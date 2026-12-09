"""Report every failure, not only the first.

`validate_all` must try all items and raise an ExceptionGroup holding every
ValueError. `count_invalid` must then handle the group with `except*`.
https://docs.python.org/3/tutorial/errors.html#raising-and-handling-multiple-unrelated-exceptions
"""


def validate(n):
    if n < 0:
        raise ValueError(f"negative: {n}")
    return n


def validate_all(numbers):
    return [validate(n) for n in numbers]


def count_invalid(numbers):
    try:
        validate_all(numbers)
    except ValueError:
        return 1
    return 0
