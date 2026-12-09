def test_multiline(ex, tmp_path):
    file = tmp_path / "pyproject.toml"
    file.write_text('[project]\ndependencies = [\n  "a[extra]>=1",  # comment\n  "b",\n]\n')
    assert ex.dependencies(file) == ["a[extra]>=1", "b"]


def test_missing(ex, tmp_path):
    file = tmp_path / "pyproject.toml"
    file.write_text("[tool.other]\n")
    assert ex.dependencies(file) == []
