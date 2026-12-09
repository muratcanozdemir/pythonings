"""Membership tests: list versus set.

`common` is O(len(a) * len(b)). Make it linear. Keep the order of `a` and list
every value once.
https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset
"""


def common(a, b):
    result = []
    for x in a:
        if x in b and x not in result:
            result.append(x)
    return result
