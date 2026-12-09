"""A race condition.

Read, pause, write: other threads slip into the gap and updates get lost. Guard
the update so that concurrent deposits all count. Keep the `on_read` call between
the read and the write; the check uses it to widen the gap.
https://docs.python.org/3/library/threading.html#lock-objects
"""


class Account:
    def __init__(self, on_read=lambda: None):
        self.balance = 0
        self.on_read = on_read

    def deposit(self, amount):
        current = self.balance
        self.on_read()
        self.balance = current + amount
