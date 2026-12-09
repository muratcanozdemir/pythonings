from helpers import mypy_errors, references


def test_prices(ex):
    assert [ex.price(drink) for drink in ex.Drink] == [3, 1, 2]


def test_exhaustive(ex, target):
    assert "assert_never" in references(ex, "price")
    assert not mypy_errors(target), mypy_errors(target)
