"""The mutable default argument.

The default list is created once, when the function is defined, and then shared
by every call that does not pass one. Fix it.
https://docs.python.org/3/faq/programming.html#why-are-default-values-shared-between-objects
"""


def append_item(item, seq=[]):
    seq.append(item)
    return seq
