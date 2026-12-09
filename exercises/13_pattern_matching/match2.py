"""Class patterns and guards: evaluate an expression tree.

Complete `evaluate` with `match`. Dividing by zero returns infinity; an unknown
node raises TypeError.
https://peps.python.org/pep-0636/
"""

from dataclasses import dataclass


@dataclass
class Num:
    value: float


@dataclass
class Neg:
    operand: object


@dataclass
class BinOp:
    op: str
    left: object
    right: object


def evaluate(node) -> float:
    pass  # TODO
