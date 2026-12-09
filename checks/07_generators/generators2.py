import inspect


def test_deeply_nested(ex):
    assert inspect.isgeneratorfunction(ex.flatten)
    assert list(ex.flatten([1, [2, [3, [4, "five"]]], 6])) == [1, 2, 3, 4, "five", 6]
