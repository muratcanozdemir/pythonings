def test_sequence(ex):
    assert ex.chunks([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_any_iterable(ex):
    assert ex.chunks((n for n in range(5)), 3) == [[0, 1, 2], [3, 4]]
