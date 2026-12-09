"""Replace a chain of isinstance checks with `functools.singledispatch`.

Other code must be able to teach `describe` about new types with
`describe.register`, without editing this file.
https://docs.python.org/3/library/functools.html#functools.singledispatch
"""


def describe(value):
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, int):
        return f"the number {value}"
    if isinstance(value, list):
        return f"a list of {len(value)}"
    return "something else"
