from pathlib import Path


def test_finds_nested_files(ex, tmp_path):
    (tmp_path / "sub").mkdir()
    for name in ("a.py", "b.txt", "sub/c.py"):
        (tmp_path / name).write_text("")
    files = ex.list_py_files(str(tmp_path))
    assert files == [tmp_path / "a.py", tmp_path / "sub" / "c.py"]
    assert all(isinstance(file, Path) for file in files)


def test_no_os(ex):
    assert not hasattr(ex, "os"), "drop the os import"
