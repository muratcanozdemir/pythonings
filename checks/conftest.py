"""Load the file under test (an exercise or its solution) as the ``ex`` fixture."""

import importlib.util
import os
import sys
from pathlib import Path

import pytest


@pytest.fixture
def target() -> Path:
    return Path(os.environ["PYTHONINGS_TARGET"])


@pytest.fixture
def ex(target):
    name = f"exercise_{target.stem}"
    spec = importlib.util.spec_from_file_location(name, target)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
        yield module
    finally:
        sys.modules.pop(name, None)
