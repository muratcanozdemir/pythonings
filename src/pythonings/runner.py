"""Run the checks of one exercise in a fresh interpreter."""

import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from pythonings.curriculum import Exercise

TIMEOUT_SECONDS = 120


@dataclass(frozen=True, slots=True)
class Result:
    passed: bool
    output: str


def run(exercise: Exercise, *, target: Path | None = None, color: bool = False) -> Result:
    """Check ``target``, which defaults to the learner's copy of the exercise."""
    command = [
        sys.executable,
        "-m",
        "pytest",
        str(exercise.check),
        "-c",
        str(exercise.root / "checks" / "pytest.ini"),
        f"--color={'yes' if color else 'no'}",
    ]
    env = os.environ | {
        "PYTHONINGS_TARGET": str(target or exercise.path),
        "PYTHONDONTWRITEBYTECODE": "1",
        # Otherwise Windows pipes use a legacy code page.
        "PYTHONUTF8": "1",
    }
    try:
        process = subprocess.run(
            command,
            cwd=exercise.root,
            env=env,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        message = f"Timed out after {TIMEOUT_SECONDS} seconds. Is there an endless loop?"
        return Result(False, message)
    return Result(process.returncode == 0, process.stdout + process.stderr)
