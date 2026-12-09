"""Command line interface."""

import argparse
import io
import os
import subprocess
import sys
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pythonings import curriculum, runner, ui
from pythonings.curriculum import Exercise
from pythonings.state import State
from pythonings.watch import current_exercise, watch

BACKUP_DIR = ".pythonings-backup"


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pythonings",
        description="Learn advanced Python by fixing small programs.",
        suggest_on_error=True,
    )
    commands = parser.add_subparsers(dest="command", metavar="command")
    commands.add_parser("watch", help="re-check the current exercise on every save (default)")
    commands.add_parser("list", help="show all exercises and your progress")
    commands.add_parser("verify", help="check every exercise")
    for name, text in (
        ("run", "check one exercise"),
        ("hint", "show a hint"),
        ("solution", "show the reference solution of a solved exercise"),
    ):
        commands.add_parser(name, help=text).add_argument("name", nargs="?")
    reset = commands.add_parser("reset", help="restore an exercise to its original state")
    reset.add_argument("name")
    reset.add_argument("--ref", default="HEAD", help="git revision to restore from")
    return parser


def _list(exercises: list[Exercise], state: State) -> int:
    topic = None
    for exercise in exercises:
        if exercise.topic != topic:
            topic = exercise.topic
            print(ui.paint(f"\n{topic}", "bold"))
        mark = ui.paint("✓", "green") if exercise.name in state.done else "·"
        arrow = "  ← current" if exercise.name == state.current else ""
        print(f"  {mark} {exercise.name}{arrow}")
    print(f"\n{ui.progress_bar(len(state.done), len(exercises))}")
    return 0


def _run(exercise: Exercise, state: State) -> int:
    result = runner.run(exercise, color=ui.use_color())
    print(result.output)
    state.current = exercise.name
    state.mark(exercise.name, passed=result.passed)
    if result.passed:
        print(ui.paint(f"✓ {exercise.name} passes.", "green"))
        return 0
    print(ui.paint(f"✗ {exercise.name} does not pass yet.", "red"))
    return 1


def _verify(exercises: list[Exercise], state: State) -> int:
    with ThreadPoolExecutor(max_workers=os.process_cpu_count()) as pool:
        for exercise, result in zip(exercises, pool.map(runner.run, exercises), strict=True):
            mark = ui.paint("✓", "green") if result.passed else ui.paint("✗", "red")
            print(f"{mark} {exercise.name}", flush=True)
            state.mark(exercise.name, passed=result.passed)
    print(f"\n{ui.progress_bar(len(state.done), len(exercises))}")
    return 0 if len(state.done) == len(exercises) else 1


def _solution(exercise: Exercise) -> int:
    if not runner.run(exercise).passed:
        print(f"Solve {exercise.name} first. Try `pythonings hint {exercise.name}`.")
        return 1
    print(exercise.solution.read_text(encoding="utf-8"))
    return 0


def _reset(exercise: Exercise, state: State, ref: str) -> int:
    relative = exercise.path.relative_to(exercise.root).as_posix()
    shown = subprocess.run(
        ["git", "show", f"{ref}:./{relative}"], cwd=exercise.root, capture_output=True
    )
    if shown.returncode:
        print(shown.stderr.decode(errors="replace").strip())
        return 1
    backup = exercise.root / BACKUP_DIR / f"{exercise.name}.py"
    backup.parent.mkdir(exist_ok=True)
    if exercise.path.exists():
        exercise.path.copy(backup)
    exercise.path.write_bytes(shown.stdout)
    state.mark(exercise.name, passed=False)
    print(f"Restored {relative}. Your previous version is in {backup.relative_to(exercise.root)}.")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    # Consoles that cannot show a check mark must not crash the runner.
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(errors="replace")
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        root = curriculum.find_root(Path.cwd())
    except FileNotFoundError as error:
        parser.error(f"{error}. Run this inside a clone of the pythonings repository.")

    exercises = curriculum.load(root)
    state = State.load(root)
    by_name = {exercise.name: exercise for exercise in exercises}

    # Forget progress on exercises that no longer exist.
    state.done.intersection_update(by_name)

    name = getattr(args, "name", None)
    if name is not None and name not in by_name:
        parser.error(f"unknown exercise {name!r}; see `pythonings list`")
    exercise = by_name[name] if name else current_exercise(exercises, state)

    try:
        match args.command:
            case "list":
                return _list(exercises, state)
            case "verify":
                return _verify(exercises, state)
            case None | "watch":
                return watch(exercises, state)

        if exercise is None:
            print("Every exercise is solved. Name one to revisit it.")
            return 0
        match args.command:
            case "run":
                return _run(exercise, state)
            case "hint":
                print(f"{exercise.name}: {exercise.hint}")
                return 0
            case "solution":
                return _solution(exercise)
            case "reset":
                return _reset(exercise, state, args.ref)
            case unknown:
                raise AssertionError(f"unhandled command: {unknown}")
    except KeyboardInterrupt:
        print()
        return 130
