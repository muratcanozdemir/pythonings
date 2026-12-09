# Generators

A function containing `yield` returns a generator. Its body runs only as values
are requested, so it can describe endless sequences and process data that does
not fit in memory.

```python
def countdown(n):
    while n:
        yield n
        n -= 1
    return "lift off"

def launch():
    message = yield from countdown(3)   # delegates, and receives the return value
    yield message
```

Generator expressions chain into pipelines in which each item travels through
every stage before the next one is read.

## Exercises

- [`generators1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/07_generators/generators1.py)
- [`generators2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/07_generators/generators2.py)
- [`generators3`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/07_generators/generators3.py)

## Further reading

- [Functional programming HOWTO](https://docs.python.org/3/howto/functional.html)
- [Yield expressions](https://docs.python.org/3/reference/expressions.html#yield-expressions)
