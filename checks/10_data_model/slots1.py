import pytest


def test_no_instance_dict(ex):
    pixel = ex.Pixel(1, 2)
    assert (pixel.x, pixel.y, pixel.color) == (1, 2, "black")
    assert not hasattr(pixel, "__dict__")


def test_typos_fail(ex):
    with pytest.raises(AttributeError):
        ex.Pixel(1, 2).colour = "red"
