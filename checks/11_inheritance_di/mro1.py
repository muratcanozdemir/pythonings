def test_each_logger_runs_once(ex, capsys):
    ex.App().log("hi")
    assert capsys.readouterr().out.splitlines() == [
        "FileLogger: hi",
        "ConsoleLogger: hi",
        "Logger: hi",
    ]
