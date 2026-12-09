from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    kind: str
    amount: int


def signed(entry):
    match entry:
        case Entry("in", amount):
            return amount
        case Entry("out", amount):
            return -amount
        case _:
            raise ValueError(f"unknown entry: {entry}")


class Ledger(Sequence):
    def __init__(self):
        self._entries = []

    def __getitem__(self, index):
        return self._entries[index]

    def __len__(self):
        return len(self._entries)

    @property
    def balance(self):
        return sum(map(signed, self))

    def add(self, entry):
        if self.balance + signed(entry) < 0:
            raise ValueError("insufficient funds")
        self._entries.append(entry)
