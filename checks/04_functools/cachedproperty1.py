def test_computed_once_per_instance(ex):
    first, second = ex.Report([1, 2]), ex.Report([5])
    assert (first.total, first.total, second.total) == (3, 3, 5)
    assert first.computations == 1
    assert second.computations == 1


def test_lazy(ex):
    assert ex.Report([1]).computations == 0
