def test_equality(ex):
    assert ex.Point(1, 2) == ex.Point(1, 2)
    assert ex.Point(1, 2) != ex.Point(2, 1)
    assert ex.Point(1, 2) != (1, 2)
    assert ex.Point(1, 2).__eq__((1, 2)) is NotImplemented


def test_hashing(ex):
    assert len({ex.Point(1, 2), ex.Point(1, 2)}) == 1


def test_repr(ex):
    assert repr(ex.Point(1, 2)) == "Point(1, 2)"
