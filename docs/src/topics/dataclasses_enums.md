# Dataclasses and enums

`@dataclass` generates `__init__`, `__repr__` and `__eq__` from annotated class
attributes. Options add more: `frozen=True` forbids assignment and makes
instances hashable, `order=True` adds comparisons, `slots=True` drops the
instance dictionary, `kw_only=True` forces keyword arguments.

An enum names a closed set of values. `StrEnum` members are also strings, and
`Flag` members combine with `|`:

```python
from enum import Flag, auto

class Style(Flag):
    BOLD = auto()
    ITALIC = auto()

both = Style.BOLD | Style.ITALIC
Style.BOLD in both      # True
```

## Exercises

- [`dataclasses1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/12_dataclasses_enums/dataclasses1.py)
- [`dataclasses2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/12_dataclasses_enums/dataclasses2.py)
- [`enums1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/12_dataclasses_enums/enums1.py)

## Further reading

- [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [enum](https://docs.python.org/3/library/enum.html)
