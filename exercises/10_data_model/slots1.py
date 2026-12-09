"""Millions of small objects.

Give `Pixel` a fixed set of attributes with `__slots__`, so instances carry no
per-object dictionary and misspelled attributes are rejected.
https://docs.python.org/3/reference/datamodel.html#slots
"""


class Pixel:
    def __init__(self, x, y, color="black"):
        self.x = x
        self.y = y
        self.color = color
