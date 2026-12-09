from collections import Counter


def test_count_items(ex):
    result = ex.count_items("abacba")
    assert result == {"a": 3, "b": 2, "c": 1}
    assert isinstance(result, Counter), "return a Counter"


def test_top(ex):
    assert ex.top("abacba", 2) == [("a", 3), ("b", 2)]
    assert ex.top("xy", 5) == [("x", 1), ("y", 1)]
