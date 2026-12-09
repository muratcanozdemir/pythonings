from itertools import count, islice

from helpers import references


def test_endless_streams(ex):
    def evens():
        yield from (n for n in islice(count(0, 2), 1000))
        raise AssertionError("consumed the whole stream")

    assert list(islice(ex.merged(evens(), count(1, 2)), 5)) == [0, 1, 2, 3, 4]


def test_largest(ex):
    assert ex.largest(iter([3, 9, 1, 7]), 2) == [9, 7]
    assert "nlargest" in references(ex, "largest")
