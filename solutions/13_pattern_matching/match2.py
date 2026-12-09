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
    match node:
        case Num(value):
            return value
        case Neg(operand):
            return -evaluate(operand)
        case BinOp("+", left, right):
            return evaluate(left) + evaluate(right)
        case BinOp("*", left, right):
            return evaluate(left) * evaluate(right)
        case BinOp("/", left, right) if (divisor := evaluate(right)) != 0:
            return evaluate(left) / divisor
        case BinOp("/"):
            return float("inf")
        case _:
            raise TypeError(f"cannot evaluate {node!r}")
