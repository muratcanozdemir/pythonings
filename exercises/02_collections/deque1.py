"""A fixed-size history.

Keeping the last N items in a list means popping from the front, which moves every
remaining element. Use a `collections.deque` that discards old items by itself.
https://docs.python.org/3/library/collections.html#collections.deque
"""


class History:
    def __init__(self, size):
        self.size = size
        self.items = []

    def add(self, item):
        self.items.append(item)
        if len(self.items) > self.size:
            self.items.pop(0)
