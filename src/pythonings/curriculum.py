"""The exercise manifest (``info.toml``) and the files that belong to each entry."""

import tomllib
from dataclasses import dataclass
from pathlib import Path

MANIFEST = "info.toml"


@dataclass(frozen=True, slots=True)
class Exercise:
    root: Path
    topic: str
    name: str
    hint: str

    @property
    def path(self) -> Path:
        return self.root / "exercises" / self.topic / f"{self.name}.py"

    @property
    def solution(self) -> Path:
        return self.root / "solutions" / self.topic / f"{self.name}.py"

    @property
    def check(self) -> Path:
        return self.root / "checks" / self.topic / f"{self.name}.py"


def find_root(start: Path) -> Path:
    """Return the closest directory at or above ``start`` that holds the manifest."""
    start = start.resolve()
    for directory in (start, *start.parents):
        if (directory / MANIFEST).is_file():
            return directory
    raise FileNotFoundError(f"no {MANIFEST} found in {start} or any parent directory")


def load(root: Path) -> list[Exercise]:
    """Read every exercise, in the order they should be solved."""
    with (root / MANIFEST).open("rb") as file:
        manifest = tomllib.load(file)
    return [
        Exercise(root, entry["topic"], entry["name"], entry["hint"].strip())
        for entry in manifest["exercises"]
    ]
