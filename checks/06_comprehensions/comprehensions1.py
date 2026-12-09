import ast

from helpers import contains


def test_results(ex):
    assert ex.squares_until(4) == [0, 1, 4, 9]
    assert ex.unique_letters(["hi", "high"]) == {"h", "i", "g"}
    assert ex.invert({"a": 1}) == {1: "a"}


def test_comprehensions(ex):
    for name, kind in [
        ("squares_until", ast.ListComp),
        ("unique_letters", ast.SetComp),
        ("invert", ast.DictComp),
    ]:
        assert contains(ex, name, kind), f"{name} should use a comprehension"
        assert not contains(ex, name, ast.For, ast.While), f"{name} still has a loop"
