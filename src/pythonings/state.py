"""Learner progress, kept in a small JSON file at the repository root."""

import json
from dataclasses import dataclass, field
from pathlib import Path

STATE_FILE = ".pythonings-state.json"


@dataclass(slots=True)
class State:
    file: Path
    done: set[str] = field(default_factory=set)
    current: str | None = None

    @classmethod
    def load(cls, root: Path) -> State:
        file = root / STATE_FILE
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
            return cls(file, set(data["done"]), data["current"])
        except FileNotFoundError, ValueError, KeyError, TypeError:
            return cls(file)

    def save(self) -> None:
        data = {"current": self.current, "done": sorted(self.done)}
        temporary = self.file.with_suffix(".tmp")
        temporary.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        temporary.replace(self.file)

    def mark(self, name: str, *, passed: bool) -> None:
        if passed:
            self.done.add(name)
        else:
            self.done.discard(name)
        self.save()
