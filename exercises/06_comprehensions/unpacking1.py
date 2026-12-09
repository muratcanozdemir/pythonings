"""Unpacking replaces indexing and slicing.

Rewrite the functions with starred targets and `**` merging. `first_middle_last`
must work for any iterable, and `with_defaults` must not modify its arguments.
https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists
"""


def first_middle_last(items):
    return items[0], items[1:-1], items[len(items) - 1]


def with_defaults(options):
    defaults = {"color": "blue", "size": 1}
    for key in options:
        defaults[key] = options[key]
    return defaults
