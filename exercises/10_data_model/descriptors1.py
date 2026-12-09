"""Reusable validation with a descriptor.

Write `Positive` so that assigning zero or a negative number to a managed
attribute raises ValueError naming the attribute. Each instance keeps its own
value.
https://docs.python.org/3/howto/descriptor.html
"""


class Positive:
    pass  # TODO


class Box:
    width = Positive()
    height = Positive()

    def __init__(self, width, height):
        self.width = width
        self.height = height
