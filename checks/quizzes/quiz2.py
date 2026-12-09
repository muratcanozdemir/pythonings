from collections.abc import Sequence
from dataclasses import FrozenInstanceError

import pytest


def test_ledger(ex):
    ledger = ex.Ledger()
    ledger.add(ex.Entry("in", 10))
    ledger.add(ex.Entry("out", 4))
    assert isinstance(ledger, Sequence)
    assert (len(ledger), ledger.balance) == (2, 6)
    assert ex.Entry("in", 10) in ledger


def test_no_overdraft(ex):
    ledger = ex.Ledger()
    with pytest.raises(ValueError):
        ledger.add(ex.Entry("out", 1))
    assert len(ledger) == 0


def test_entries_are_frozen(ex):
    entry = ex.Entry("in", 1)
    with pytest.raises(FrozenInstanceError):
        entry.amount = 2
