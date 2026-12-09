from functools import partial


def test_values(ex):
    assert ex.square(3) == 9
    assert ex.cube(3) == 27


def test_are_partials(ex):
    for function in (ex.square, ex.cube):
        assert isinstance(function, partial)
        assert function.func is ex.power
