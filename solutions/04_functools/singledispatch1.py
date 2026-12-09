from functools import singledispatch


@singledispatch
def describe(value):
    return "something else"


@describe.register
def _(value: bool):
    return "yes" if value else "no"


@describe.register
def _(value: int):
    return f"the number {value}"


@describe.register
def _(value: list):
    return f"a list of {len(value)}"
