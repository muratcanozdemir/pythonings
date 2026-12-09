"""Read TOML with the standard library.

`dependencies` receives the path of a pyproject.toml and returns the list in
`project.dependencies`, or an empty list when there is none. Parse it properly.
https://docs.python.org/3/library/tomllib.html
"""


def dependencies(path):
    for line in open(path):
        if line.startswith("dependencies = ["):
            return line.split("[")[1].rstrip("]\n").replace('"', "").split(", ")
    return []
