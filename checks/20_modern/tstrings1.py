import pytest


def test_escapes_values_only(ex):
    name = "<script>"
    assert ex.html(t"<b>{name}</b>") == "<b>&lt;script&gt;</b>"


def test_format_and_conversion(ex):
    assert ex.html(t"{3.14159:.2f} {'a'!r}") == "3.14 &#x27;a&#x27;"


def test_rejects_plain_strings(ex):
    assert ex.html(t"") == ""
    with pytest.raises((TypeError, AttributeError)):
        ex.html(42)
