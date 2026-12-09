import logging


class Loud(list):
    formatted = 0

    def __str__(self):
        self.formatted += 1
        return "loud"


def test_lazy_formatting(ex, caplog):
    items = Loud([1])
    with caplog.at_level(logging.WARNING):
        assert ex.process(items) == 1
    assert items.formatted == 0, "do not format messages that are discarded"


def test_named_logger(ex, caplog):
    with caplog.at_level(logging.INFO):
        ex.process([1, 2])
    [record] = caplog.records
    assert record.name == ex.__name__
    assert record.getMessage() == "processing [1, 2]"
