from dataclasses import FrozenInstanceError

import pytest


def test_ordering_and_hashing(ex):
    assert ex.Version(1, 2) < ex.Version(1, 10)
    assert len({ex.Version(1), ex.Version(1, 0, 0)}) == 1


def test_immutable(ex):
    version = ex.Version(1)
    with pytest.raises(FrozenInstanceError):
        version.major = 2
    assert not hasattr(version, "__dict__")


def test_validation_and_bump(ex):
    with pytest.raises(ValueError):
        ex.Version(1, -1)
    assert ex.Version(1, 2, 3).bump_minor() == ex.Version(1, 3, 0)
