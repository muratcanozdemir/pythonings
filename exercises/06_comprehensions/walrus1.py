"""Call once, then both test and keep the result.

`parsed_numbers` calls `parse` twice for every line. Use the assignment
expression `:=` so each line is parsed exactly once.
https://docs.python.org/3/reference/expressions.html#assignment-expressions
"""


def parsed_numbers(lines, parse):
    """The results of `parse`, leaving out the lines for which it returns None."""
    return [parse(line) for line in lines if parse(line) is not None]
