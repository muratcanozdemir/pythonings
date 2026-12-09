from collections.abc import Iterable
from typing import Protocol, runtime_checkable


@runtime_checkable
class HasArea(Protocol):
    def area(self) -> float: ...


def total_area(shapes: Iterable[object]) -> float:
    return sum((shape.area() for shape in shapes if isinstance(shape, HasArea)), 0.0)
