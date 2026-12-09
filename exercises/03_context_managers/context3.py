"""The context manager protocol, by hand.

Complete `Transaction`. Operations added inside the `with` block are appended to
`log` only if the block succeeds. If it raises, nothing is written and the
exception keeps propagating.
https://docs.python.org/3/reference/datamodel.html#context-managers
"""


class Transaction:
    def __init__(self, log: list):
        self.log = log
        self.pending = []

    def add(self, operation):
        self.pending.append(operation)
