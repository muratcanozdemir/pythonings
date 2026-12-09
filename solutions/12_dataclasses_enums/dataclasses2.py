from dataclasses import dataclass, replace


@dataclass(frozen=True, order=True, slots=True)
class Version:
    major: int
    minor: int = 0
    patch: int = 0

    def __post_init__(self):
        if min(self.major, self.minor, self.patch) < 0:
            raise ValueError("version parts cannot be negative")

    def bump_minor(self):
        return replace(self, minor=self.minor + 1, patch=0)
