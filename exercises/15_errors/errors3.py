"""Add context to an exception in flight.

When `parse` fails, a traceback should say which line was at fault. Keep the
original exception type and add a note "line N" (counting from 1).
https://docs.python.org/3/library/exceptions.html#BaseException.add_note
"""


def parse(lines):
    return [int(line) for line in lines]
