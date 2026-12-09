"""An expensive attribute, computed on first access and then remembered.

`total` is recomputed on every access. Make it run once per instance, while
callers keep reading `report.total` without parentheses.
https://docs.python.org/3/library/functools.html#functools.cached_property
"""


class Report:
    def __init__(self, rows):
        self.rows = rows
        self.computations = 0

    @property
    def total(self):
        self.computations += 1
        return sum(self.rows)
