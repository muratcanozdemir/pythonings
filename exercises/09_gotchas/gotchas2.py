"""Class attributes are shared between all instances.

Each `Basket` must have its own items, while `Basket.created` keeps counting how
many baskets were ever made.
https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables
"""


class Basket:
    created = 0
    items = []

    def __init__(self):
        self.created += 1

    def add(self, item):
        self.items.append(item)
