# Context managers

`with` guarantees clean-up: whatever happens in the block, the exit code runs.
It is the right tool for files, locks, transactions and temporary changes.

There are two ways to write one. A class implements `__enter__` and `__exit__`.
A generator decorated with `contextlib.contextmanager` yields exactly once:

```python
from contextlib import contextmanager

@contextmanager
def announced(name):
    print("enter", name)
    try:
        yield name
    finally:
        print("exit", name)
```

Without the `try`, an exception in the block would skip the clean-up. The module
also offers `suppress`, `closing`, `redirect_stdout` and `chdir`.

## Exercises

- [`context1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/03_context_managers/context1.py)
- [`context2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/03_context_managers/context2.py)
- [`context3`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/03_context_managers/context3.py)

## Further reading

- [contextlib](https://docs.python.org/3/library/contextlib.html)
- [The with statement](https://docs.python.org/3/reference/compound_stmts.html#with)
