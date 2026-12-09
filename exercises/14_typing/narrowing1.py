"""Exhaustiveness checking.

`price` silently returns None for a drink someone adds later. Make mypy catch a
missing case: use `match` and finish with `typing.assert_never`. While you are at
it, handle the new TEA member.
https://docs.python.org/3/library/typing.html#typing.assert_never
"""

from enum import Enum, auto


class Drink(Enum):
    COFFEE = auto()
    WATER = auto()
    TEA = auto()


def price(drink: Drink) -> int | None:
    if drink is Drink.COFFEE:
        return 3
    if drink is Drink.WATER:
        return 1
    return None
