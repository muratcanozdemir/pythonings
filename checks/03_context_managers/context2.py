import pytest


def test_sets_and_restores(ex):
    settings = {"debug": False}
    with ex.temporary_setting(settings, "debug", True):
        assert settings["debug"] is True
    assert settings == {"debug": False}


def test_restores_after_an_error(ex):
    settings = {"debug": False}
    with pytest.raises(RuntimeError), ex.temporary_setting(settings, "debug", True):
        raise RuntimeError
    assert settings == {"debug": False}


def test_removes_new_keys(ex):
    settings = {}
    with ex.temporary_setting(settings, "color", "red"):
        pass
    assert settings == {}
