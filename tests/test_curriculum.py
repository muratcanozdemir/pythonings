"""Every exercise must fail as shipped, and every reference solution must pass."""

from pathlib import Path

import pytest

from pythonings import curriculum, runner

ROOT = curriculum.find_root(Path(__file__).parent)
EXERCISES = curriculum.load(ROOT)
by_name = pytest.mark.parametrize("exercise", EXERCISES, ids=lambda exercise: exercise.name)


@by_name
def test_exercise_fails_as_shipped(exercise):
    assert not runner.run(exercise).passed


@by_name
def test_solution_passes(exercise):
    result = runner.run(exercise, target=exercise.solution)
    assert result.passed, result.output


def test_names_are_unique():
    names = [exercise.name for exercise in EXERCISES]
    assert len(names) == len(set(names))


def test_every_file_is_in_the_manifest():
    for folder in ("exercises", "solutions", "checks"):
        found = {(path.parent.name, path.stem) for path in (ROOT / folder).glob("*/*.py")}
        assert found == {(exercise.topic, exercise.name) for exercise in EXERCISES}, folder
