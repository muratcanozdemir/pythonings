def test_sentinel(ex):
    values = [1, 2]
    assert ex.with_sentinel(values) == [1, 2, 999]
    assert values == [1, 2]


def test_nested(ex):
    grid = [[0, 0], [0, 0]]
    assert ex.increment_cell(grid, 1, 0) == [[0, 0], [1, 0]]
    assert grid == [[0, 0], [0, 0]]
