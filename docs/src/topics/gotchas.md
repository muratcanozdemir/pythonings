# Gotchas

These are not obscure. They follow from a few rules that are easy to forget:

* Default values are evaluated once, when the function is defined.
* Assignment never copies; it binds another name to the same object.
* A class attribute is shared until an instance attribute shadows it.
* A closure looks a variable up when it is *called*.
* `float` is binary, so most decimal fractions are approximations.

```python
rows = [[0] * 3] * 2
rows[0][0] = 1
rows            # [[1, 0, 0], [1, 0, 0]]  the same inner list twice
```

## Exercises

- [`gotchas1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/09_gotchas/gotchas1.py)
- [`gotchas2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/09_gotchas/gotchas2.py)
- [`gotchas3`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/09_gotchas/gotchas3.py)
- [`gotchas4`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/09_gotchas/gotchas4.py)
- [`gotchas5`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/09_gotchas/gotchas5.py)

## Further reading

- [Programming FAQ](https://docs.python.org/3/faq/programming.html)
- [Floating point](https://docs.python.org/3/tutorial/floatingpoint.html)
