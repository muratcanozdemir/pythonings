"""Immutable, ordered value objects.

Make `Version` a frozen, ordered dataclass with slots, keyword-free construction
`Version(1, 2, 3)`, and a ValueError for negative parts. Add a `bump_minor`
method returning a new Version with patch reset to 0.
https://docs.python.org/3/library/dataclasses.html#dataclasses.replace
"""


class Version:
    def __init__(self, major, minor=0, patch=0):
        self.major = major
        self.minor = minor
        self.patch = patch
