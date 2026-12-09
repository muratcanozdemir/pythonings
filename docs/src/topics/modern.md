# Modern Python

Three things worth knowing in current Python:

**Template strings** (3.14) look like f-strings but produce a `Template`, so
your code sees the values before they are put into the text.

**Deferred annotations** (3.14) are evaluated only when somebody asks, so forward
references work without quotes. `annotationlib` reads them in the form you need.

**`tomllib`** (3.11) reads TOML, the format of `pyproject.toml`.

## Exercises

- [`tstrings1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/20_modern/tstrings1.py)
- [`annotations1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/20_modern/annotations1.py)
- [`tomllib1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/20_modern/tomllib1.py)

## Further reading

- [What's new in 3.14](https://docs.python.org/3/whatsnew/3.14.html)
- [string.templatelib](https://docs.python.org/3/library/string.templatelib.html)
- [annotationlib](https://docs.python.org/3/library/annotationlib.html)
