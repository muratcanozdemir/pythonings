from helpers import references


def test_dots_in_directory_names(ex, tmp_path):
    folder = tmp_path / "v1.2"
    folder.mkdir()
    source = folder / "notes.txt"
    source.write_text("héllo", encoding="utf-8")
    result = ex.uppercase_copy(source)
    assert result == folder / "notes.upper"
    assert result.read_text(encoding="utf-8") == "HÉLLO"


def test_uses_path_methods(ex):
    assert "open" not in references(ex, "uppercase_copy")
