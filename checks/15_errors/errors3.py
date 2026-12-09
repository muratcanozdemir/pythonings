import pytest


def test_valid(ex):
    assert ex.parse(["1", "2"]) == [1, 2]


def test_note(ex):
    with pytest.raises(ValueError) as info:
        ex.parse(["1", "two"])
    assert info.value.__notes__ == ["line 2"]
