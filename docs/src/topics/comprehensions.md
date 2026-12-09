# Comprehensions and unpacking

A comprehension states what the result contains. Use one when you are building a
collection, and a `for` loop when you are doing something with side effects.

Unpacking names the parts of a value at the point where you receive it:

```python
head, *tail = [1, 2, 3]
(x, y), label = (4, 5), "corner"
doubled = [*tail, *tail]        # [2, 3, 2, 3]
```

The *walrus* operator `:=` assigns inside an expression, which helps when a value
is both tested and used.

## Exercises

- [`comprehensions1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/06_comprehensions/comprehensions1.py)
- [`unpacking1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/06_comprehensions/unpacking1.py)
- [`walrus1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/06_comprehensions/walrus1.py)

## Further reading

- [Data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [PEP 572](https://peps.python.org/pep-0572/)
