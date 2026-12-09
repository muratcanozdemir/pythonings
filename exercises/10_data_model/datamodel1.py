"""Equality and hashing go together.

Two `Point`s with the same coordinates must be equal and count once in a set.
Comparing a Point with another type must not raise.
https://docs.python.org/3/reference/datamodel.html#object.__hash__

Write the methods by hand here; dataclasses come later.
"""


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
