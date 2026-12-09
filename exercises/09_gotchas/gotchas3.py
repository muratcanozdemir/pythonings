"""Aliases and shallow copies.

Neither function may modify its argument. Note that copying the outer list does
not copy the lists inside it.
https://docs.python.org/3/library/copy.html
"""


def with_sentinel(values):
    result = values
    result.append(999)
    return result


def increment_cell(grid, row, column):
    result = list(grid)
    result[row][column] += 1
    return result
