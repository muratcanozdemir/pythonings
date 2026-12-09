def validate(n):
    if n < 0:
        raise ValueError(f"negative: {n}")
    return n


def validate_all(numbers):
    valid, errors = [], []
    for n in numbers:
        try:
            valid.append(validate(n))
        except ValueError as error:
            errors.append(error)
    if errors:
        raise ExceptionGroup("invalid numbers", errors)
    return valid


def count_invalid(numbers):
    count = 0
    try:
        validate_all(numbers)
    except* ValueError as group:
        count = len(group.exceptions)
    return count
