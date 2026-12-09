def parsed_numbers(lines, parse):
    """The results of `parse`, leaving out the lines for which it returns None."""
    return [number for line in lines if (number := parse(line)) is not None]
