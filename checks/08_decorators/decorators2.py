import pytest


def flaky(errors):
    calls = []

    def function():
        calls.append(None)
        if len(calls) <= len(errors):
            raise errors[len(calls) - 1]
        return len(calls)

    return function, calls


def test_succeeds_eventually(ex):
    function, _ = flaky([OSError(), OSError()])
    assert ex.retry(3, OSError)(function)() == 3


def test_gives_up(ex):
    function, calls = flaky([OSError()] * 5)
    with pytest.raises(OSError):
        ex.retry(2, OSError)(function)()
    assert len(calls) == 2


def test_other_errors_are_not_retried(ex):
    function, calls = flaky([KeyError()])
    with pytest.raises(KeyError):
        ex.retry(3, OSError)(function)()
    assert len(calls) == 1
