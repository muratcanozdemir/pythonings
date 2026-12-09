from dataclasses import is_dataclass


def test_dataclass(ex):
    assert is_dataclass(ex.Task)
    assert ex.Task("a") == ex.Task("a", [], False)
    assert "title='a'" in repr(ex.Task("a"))


def test_tags_are_not_shared(ex):
    first, second = ex.Task("a"), ex.Task("b")
    first.tags.append("x")
    assert second.tags == []
