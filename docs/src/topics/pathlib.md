# pathlib

A `Path` knows it is a path. Joining uses `/`, and the parts have names.

```python
from pathlib import Path

report = Path("data") / "2026" / "report.tar.gz"
report.name, report.suffix, report.stem   # ('report.tar.gz', '.gz', 'report.tar')
report.parent                             # Path('data/2026')
```

Python 3.14 adds `Path.copy` and `Path.move`. Always pass `encoding=` when
reading or writing text.

## Exercises

- [`pathlib1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/05_pathlib/pathlib1.py)
- [`pathlib2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/05_pathlib/pathlib2.py)

## Further reading

- [pathlib](https://docs.python.org/3/library/pathlib.html)
