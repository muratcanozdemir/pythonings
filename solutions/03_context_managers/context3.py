class Transaction:
    def __init__(self, log: list):
        self.log = log
        self.pending = []

    def add(self, operation):
        self.pending.append(operation)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            self.log.extend(self.pending)
        self.pending.clear()
