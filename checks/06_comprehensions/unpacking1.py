import ast

from helpers import contains


def test_any_iterable(ex):
    assert ex.first_middle_last(iter("abcd")) == ("a", ["b", "c"], "d")


def test_merging(ex):
    options = {"size": 3}
    assert ex.with_defaults(options) == {"color": "blue", "size": 3}
    assert options == {"size": 3}
    assert not contains(ex, "with_defaults", ast.For), "merge without a loop"
