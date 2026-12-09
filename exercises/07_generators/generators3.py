"""A lazy pipeline.

`first_errors` reads every line before returning the first few errors, so it
hangs on an endless stream. Make it consume only as much input as it needs.
https://docs.python.org/3/library/itertools.html#itertools.islice
"""


def first_errors(lines, limit):
    """The first `limit` lines starting with "ERROR", without that prefix."""
    stripped = [line.strip() for line in lines]
    errors = [line.removeprefix("ERROR ") for line in stripped if line.startswith("ERROR ")]
    return errors[:limit]
