from copy import deepcopy


def with_sentinel(values):
    return [*values, 999]


def increment_cell(grid, row, column):
    result = deepcopy(grid)
    result[row][column] += 1
    return result
