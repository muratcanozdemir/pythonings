from collections import deque


def test_keeps_the_latest(ex):
    history = ex.History(3)
    for n in range(5):
        history.add(n)
    assert list(history.items) == [2, 3, 4]


def test_uses_a_bounded_deque(ex):
    history = ex.History(3)
    assert isinstance(history.items, deque)
    assert history.items.maxlen == 3
