def first_middle_last(items):
    first, *middle, last = items
    return first, middle, last


def with_defaults(options):
    defaults = {"color": "blue", "size": 1}
    return defaults | options
