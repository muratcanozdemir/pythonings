from helpers import mypy_errors


class Square:
    def area(self) -> float:
        return 4.0


def test_ignores_non_shapes(ex):
    assert ex.total_area([Square(), "circle", Square()]) == 8.0


def test_protocol(ex):
    assert isinstance(Square(), ex.HasArea)
    assert not isinstance(3, ex.HasArea)


def test_types(target):
    assert not mypy_errors(target), mypy_errors(target)
