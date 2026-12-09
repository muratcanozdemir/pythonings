# Pattern matching

`match` tests the *shape* of a value and binds its parts at the same time.

```python
match event:
    case {"type": "click", "pos": (x, y)}:
        ...
    case [first, *others] if others:
        ...
    case str() | bytes():
        ...
```

A bare name in a pattern *captures*; it does not compare. To compare with a
constant, use a dotted name such as `Color.RED`. Sequence patterns do not match
strings.

## Exercises

- [`match1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/13_pattern_matching/match1.py)
- [`match2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/13_pattern_matching/match2.py)

## Further reading

- [Tutorial](https://docs.python.org/3/tutorial/controlflow.html#match-statements)
- [PEP 636](https://peps.python.org/pep-0636/)
