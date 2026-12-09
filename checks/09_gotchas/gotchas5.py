from decimal import Decimal


def test_exact(ex):
    result = ex.total(["0.10", "0.20"])
    assert result == Decimal("0.30")
    assert isinstance(result, Decimal)


def test_half_up(ex):
    assert str(ex.total(["2.665"])) == "2.67"
    assert str(ex.total([])) == "0.00"
