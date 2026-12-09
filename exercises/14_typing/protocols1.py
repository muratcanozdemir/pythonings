"""Static duck typing.

`total_area` should accept any object with an `area()` method returning a float,
whether or not it shares a base class. Define a runtime-checkable Protocol named
`HasArea`, annotate with it, and ignore objects that do not match.
https://typing.python.org/en/latest/spec/protocol.html
"""


def total_area(shapes: list) -> float:
    return sum(shape.area() for shape in shapes)
