import pytest


def test_registers_and_returns_the_function(ex):
    def say_hello():
        return "hello"

    assert ex.command(say_hello) is say_hello
    assert ex.COMMANDS["say-hello"] is say_hello


def test_rejects_duplicates(ex):
    def go():
        pass

    ex.command(go)
    with pytest.raises(ValueError):
        ex.command(go)
