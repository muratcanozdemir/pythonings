import pytest


def test_values_are_per_instance(ex):
    first, second = ex.Box(1, 2), ex.Box(3, 4)
    assert (first.width, first.height, second.width, second.height) == (1, 2, 3, 4)


def test_validation(ex):
    with pytest.raises(ValueError, match="height"):
        ex.Box(1, 0)
    box = ex.Box(1, 1)
    with pytest.raises(ValueError, match="width"):
        box.width = -5
    assert box.width == 1


def test_class_access(ex):
    assert isinstance(ex.Box.width, ex.Positive)
