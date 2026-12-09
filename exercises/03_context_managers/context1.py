"""Files close themselves when opened in a `with` block.

Replace the try/finally. Also pass an explicit encoding: the default depends on
the machine the code runs on.
https://docs.python.org/3/reference/compound_stmts.html#with
"""


def read_first_line(path):
    f = open(path)
    try:
        return f.readline().strip()
    finally:
        f.close()
