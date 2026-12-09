import ast

from helpers import contains, source_of


def test_reads_the_first_line(ex, tmp_path):
    file = tmp_path / "greeting.txt"
    file.write_text("héllo\nworld\n", encoding="utf-8")
    assert ex.read_first_line(file) == "héllo"


def test_uses_with(ex):
    assert contains(ex, "read_first_line", ast.With), "use a with block"
    assert not contains(ex, "read_first_line", ast.Try)
    assert "encoding=" in ast.unparse(source_of(ex, "read_first_line")), "pass an encoding"
