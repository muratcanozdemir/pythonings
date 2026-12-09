from helpers import mypy_errors, references


def test_behaviour(ex):
    assert ex.longest(iter(["a", "ccc", "bb"])) == "ccc"
    assert ex.longest([]) is None


def test_types(ex, target):
    assert not mypy_errors(target), mypy_errors(target)
    assert "Any" not in references(ex, "index_by_length") | references(ex, "longest")
