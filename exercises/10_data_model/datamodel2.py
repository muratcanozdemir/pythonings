"""Make your class behave like a built-in sequence.

A `Deck` must support len(), indexing, slicing, iteration, `in` and reversed().
Subclass `collections.abc.Sequence` and write only the two methods it requires.
A slice of a Deck is a Deck.
https://docs.python.org/3/library/collections.abc.html
"""


class Deck:
    def __init__(self, cards):
        self._cards = list(cards)
