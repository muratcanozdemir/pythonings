from functools import cached_property


class Report:
    def __init__(self, rows):
        self.rows = rows
        self.computations = 0

    @cached_property
    def total(self):
        self.computations += 1
        return sum(self.rows)
