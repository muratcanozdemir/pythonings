"""Flatten lists nested to any depth.

`flatten` only handles one level. Make it a recursive generator using
`yield from`. Strings are values, not containers to flatten.
https://docs.python.org/3/reference/expressions.html#yield-expressions
"""


def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(item)
        else:
            result.append(item)
    return result
