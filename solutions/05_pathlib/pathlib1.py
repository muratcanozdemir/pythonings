from pathlib import Path


def list_py_files(directory):
    return sorted(Path(directory).rglob("*.py"))
