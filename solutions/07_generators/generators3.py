from itertools import islice


def first_errors(lines, limit):
    """The first `limit` lines starting with "ERROR", without that prefix."""
    stripped = (line.strip() for line in lines)
    errors = (line.removeprefix("ERROR ") for line in stripped if line.startswith("ERROR "))
    return list(islice(errors, limit))
