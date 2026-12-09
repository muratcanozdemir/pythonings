def test_parses_each_line_once(ex):
    calls = []

    def parse(line):
        calls.append(line)
        return int(line) if line.isdigit() else None

    assert ex.parsed_numbers(["0", "x", "7"], parse) == [0, 7]
    assert calls == ["0", "x", "7"]
