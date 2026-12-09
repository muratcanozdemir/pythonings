from enum import Enum, auto
from typing import assert_never


class Drink(Enum):
    COFFEE = auto()
    WATER = auto()
    TEA = auto()


def price(drink: Drink) -> int:
    match drink:
        case Drink.COFFEE:
            return 3
        case Drink.WATER:
            return 1
        case Drink.TEA:
            return 2
        case _:
            assert_never(drink)
