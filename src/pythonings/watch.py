"""Re-run the current exercise whenever its file changes."""

import queue
import threading
import time

from pythonings import runner, ui
from pythonings.curriculum import Exercise
from pythonings.state import State

POLL_SECONDS = 0.3
HELP = "n: next  h: hint  l: list  r: rerun  q: quit  (type a letter, then Enter)"


def next_pending(exercises: list[Exercise], done: set[str], after: str | None) -> Exercise | None:
    """Return the first unsolved exercise following ``after``, wrapping around."""
    names = [exercise.name for exercise in exercises]
    start = names.index(after) + 1 if after in names else 0
    ordered = exercises[start:] + exercises[:start]
    return next((exercise for exercise in ordered if exercise.name not in done), None)


def current_exercise(exercises: list[Exercise], state: State) -> Exercise | None:
    for exercise in exercises:
        if exercise.name == state.current:
            return exercise
    return next_pending(exercises, state.done, None)


def _read_commands(commands: queue.Queue[str]) -> None:
    # A thread is used because select() does not work on stdin under Windows.
    while True:
        try:
            commands.put(input().strip().lower())
        except EOFError:
            commands.put("q")
            return


def _modified(exercise: Exercise) -> int:
    try:
        return exercise.path.stat().st_mtime_ns
    except FileNotFoundError:  # some editors replace files while saving
        return 0


def _show(exercises: list[Exercise], exercise: Exercise, state: State) -> None:
    result = runner.run(exercise, color=ui.use_color())
    state.current = exercise.name
    state.mark(exercise.name, passed=result.passed)
    if ui.use_color():
        print("\033[2J\033[H", end="")
    print(result.output)
    if result.passed:
        print(ui.paint(f"✓ {exercise.name} passes. Type n for the next exercise.", "green"))
    else:
        print(ui.paint(f"✗ {exercise.name} does not pass yet.", "red"))
    print(f"\nProgress: {ui.progress_bar(len(state.done), len(exercises))}")
    print(f"Edit:     {exercise.path.relative_to(exercise.root)}")
    print(ui.paint(HELP, "dim"), flush=True)


def watch(exercises: list[Exercise], state: State) -> int:
    exercise = current_exercise(exercises, state)
    if exercise is None:
        print(ui.paint("You solved every exercise. Well done!", "green"))
        return 0

    commands: queue.Queue[str] = queue.Queue()
    threading.Thread(target=_read_commands, args=(commands,), daemon=True).start()

    seen = _modified(exercise)
    _show(exercises, exercise, state)
    while True:
        try:
            command = commands.get_nowait()
        except queue.Empty:
            command = ""
            time.sleep(POLL_SECONDS)

        match command:
            case "q" | "quit":
                return 0
            case "h" | "hint":
                print(ui.paint(f"\nHint: {exercise.hint}\n", "yellow"), flush=True)
            case "l" | "list":
                for item in exercises:
                    mark = ui.paint("done", "green") if item.name in state.done else "    "
                    print(f"  {mark}  {item.name}")
            case "n" | "next":
                if exercise.name not in state.done:
                    print("Solve this one first, or run `pythonings run <name>` to jump.")
                    continue
                following = next_pending(exercises, state.done, exercise.name)
                if following is None:
                    print(ui.paint("You solved every exercise. Well done!", "green"))
                    return 0
                exercise = following
                seen = _modified(exercise)
                _show(exercises, exercise, state)
                continue

        modified = _modified(exercise)
        if command in ("r", "rerun") or (modified and modified != seen):
            seen = modified
            _show(exercises, exercise, state)
