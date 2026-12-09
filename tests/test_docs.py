"""The book must mention every exercise and link every chapter."""

import re
from pathlib import Path

from pythonings import curriculum

ROOT = curriculum.find_root(Path(__file__).parent)
EXERCISES = curriculum.load(ROOT)
SOURCE = ROOT / "docs" / "src"


def test_every_exercise_has_a_chapter():
    chapters = "".join(path.read_text(encoding="utf-8") for path in SOURCE.glob("topics/*.md"))
    missing = [e.name for e in EXERCISES if f"exercises/{e.topic}/{e.name}.py" not in chapters]
    assert not missing


def test_summary_matches_the_files():
    summary = (SOURCE / "SUMMARY.md").read_text(encoding="utf-8")
    linked = set(re.findall(r"\]\(([\w/.-]+\.md)\)", summary))
    files = {path.relative_to(SOURCE).as_posix() for path in SOURCE.rglob("*.md")}
    assert linked == files - {"SUMMARY.md"}


def test_exercise_count_is_current():
    introduction = (SOURCE / "introduction.md").read_text(encoding="utf-8")
    topics = len({exercise.topic for exercise in EXERCISES})
    assert f"{len(EXERCISES)} exercises in {topics} groups" in introduction
