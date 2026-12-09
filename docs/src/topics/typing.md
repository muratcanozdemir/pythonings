# Typing

Annotations are not enforced when the program runs. A type checker reads them,
and several exercises here run `mypy --strict` on your file.

* Write unions as `X | None`.
* Accept broad types (`Iterable`), return precise ones (`list`).
* Declare generics inline: `def pick[T](items: list[T]) -> T`.
* Use `Protocol` to describe what an object can *do*.
* Let `assert_never` prove that every case is handled.

```python
type Pair[T] = tuple[T, T]

def swap[T](pair: Pair[T]) -> Pair[T]:
    left, right = pair
    return right, left
```

## Exercises

- [`typing1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/14_typing/typing1.py)
- [`generics1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/14_typing/generics1.py)
- [`protocols1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/14_typing/protocols1.py)
- [`narrowing1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/14_typing/narrowing1.py)

## Further reading

- [Typing specification](https://typing.python.org/en/latest/spec/)
- [mypy](https://mypy.readthedocs.io/)
