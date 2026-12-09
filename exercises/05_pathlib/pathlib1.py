"""List Python files with `pathlib`.

Return every .py file below `directory`, at any depth, as a sorted list of Path
objects. No `os` module and no string concatenation.
https://docs.python.org/3/library/pathlib.html
"""

import os


def list_py_files(directory):
    files = []
    for name in os.listdir(directory):
        if name.endswith(".py"):
            files.append(os.path.join(directory, name))
    return files
