from helpers import mypy_errors


def test_behaviour(ex):
    assert ex.demo() == 2


def test_generic(ex):
    assert ex.first.__type_params__, "give first a type parameter"
    assert ex.Stack.__type_params__, "give Stack a type parameter"


def test_types(target):
    assert not mypy_errors(target), mypy_errors(target)
