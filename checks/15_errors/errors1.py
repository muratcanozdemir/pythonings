import pytest


def test_valid(ex):
    assert ex.load_port({"port": "80"}) == 80


@pytest.mark.parametrize(("config", "cause"), [({}, KeyError), ({"port": "x"}, ValueError)])
def test_chained(ex, config, cause):
    with pytest.raises(ex.ConfigError) as info:
        ex.load_port(config)
    assert isinstance(info.value.__cause__, cause)


def test_bugs_propagate(ex):
    with pytest.raises(TypeError):
        ex.load_port(None)
