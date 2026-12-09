import pytest
from helpers import references


def test_evaluate(ex):
    tree = ex.BinOp("+", ex.Num(1), ex.BinOp("*", ex.Num(2), ex.Neg(ex.Num(3))))
    assert ex.evaluate(tree) == -5
    assert ex.evaluate(ex.BinOp("/", ex.Num(9), ex.Num(3))) == 3


def test_division_by_zero(ex):
    assert ex.evaluate(ex.BinOp("/", ex.Num(1), ex.Num(0))) == float("inf")


def test_unknown(ex):
    with pytest.raises(TypeError):
        ex.evaluate(ex.BinOp("?", ex.Num(1), ex.Num(1)))
    with pytest.raises(TypeError):
        ex.evaluate("1")
    assert "Num" in references(ex, "evaluate")
