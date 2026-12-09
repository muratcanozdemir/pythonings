from threading import Lock


class Account:
    def __init__(self, on_read=lambda: None):
        self.balance = 0
        self.on_read = on_read
        self._lock = Lock()

    def deposit(self, amount):
        with self._lock:
            current = self.balance
            self.on_read()
            self.balance = current + amount
