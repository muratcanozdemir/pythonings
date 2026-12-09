from enum import Flag, StrEnum


def test_color(ex):
    assert issubclass(ex.Color, StrEnum)
    assert [str(color) for color in ex.Color] == ["red", "green", "blue"]
    assert ex.Color("red") is ex.Color.RED


def test_permissions(ex):
    p = ex.Permission
    assert issubclass(p, Flag)
    assert ex.can_edit(p.READ | p.WRITE)
    assert ex.can_edit(p.READ | p.WRITE | p.EXECUTE)
    assert not ex.can_edit(p.READ | p.EXECUTE)
