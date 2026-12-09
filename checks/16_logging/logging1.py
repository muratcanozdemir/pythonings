import logging

import pytest


def test_logs_the_traceback(ex, caplog, capsys):
    assert ex.divide(10, 2) == 5
    assert ex.divide(1, 0) is None
    [record] = caplog.records
    assert record.levelno == logging.ERROR
    assert record.exc_info[0] is ZeroDivisionError
    assert capsys.readouterr().out == ""


def test_other_errors_propagate(ex):
    with pytest.raises(TypeError):
        ex.divide("a", 2)
