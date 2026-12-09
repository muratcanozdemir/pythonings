def test_times_and_returns(ex, capsys):
    assert ex.slow_double(x=21) == 42
    assert "slow_double took" in capsys.readouterr().out


def test_keeps_metadata(ex):
    assert ex.slow_double.__name__ == "slow_double"
    assert ex.slow_double.__doc__ == "Double x, slowly."
