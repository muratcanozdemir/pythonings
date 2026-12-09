"""Decorators do not have to wrap anything.

Make `command` a registering decorator: it stores each function in `COMMANDS`
under the function's name, with underscores turned into hyphens, and returns the
function unchanged. Registering the same name twice raises ValueError.
https://docs.python.org/3/reference/compound_stmts.html#function-definitions
"""

COMMANDS = {}


def command(function):
    pass  # TODO
