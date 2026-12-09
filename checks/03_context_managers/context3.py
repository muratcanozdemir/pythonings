import pytest


def test_commit(ex):
    log = []
    with ex.Transaction(log) as transaction:
        transaction.add("debit")
        transaction.add("credit")
        assert log == []
    assert log == ["debit", "credit"]


def test_rollback(ex):
    log = []
    with pytest.raises(KeyError), ex.Transaction(log) as transaction:
        transaction.add("debit")
        raise KeyError("account")
    assert log == []
