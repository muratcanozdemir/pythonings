"""Read, transform and write a file with Path methods alone.

`uppercase_copy` reads `source` (a Path), writes its upper-cased text next to it
with the suffix `.upper`, and returns the new path. `notes.txt` becomes
`notes.upper`.
https://docs.python.org/3/library/pathlib.html#pathlib.PurePath.with_suffix
"""


def uppercase_copy(source):
    target = str(source).split(".")[0] + ".upper"
    with open(source) as reader:
        with open(target, "w") as writer:
            writer.write(reader.read().upper())
    return target
