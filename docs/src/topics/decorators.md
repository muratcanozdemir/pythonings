# Decorators

`@decorate` above a function means `function = decorate(function)`. Most
decorators return a wrapper; some only record the function somewhere.

A decorator that takes arguments has one more layer: calling `tag("x")` returns
the actual decorator.

```python
from functools import wraps

def tag(label):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            return f"<{label}>{function(*args, **kwargs)}</{label}>"
        return wrapper
    return decorator
```

Always apply `functools.wraps`, or the function loses its name and docstring.

## Exercises

- [`decorators1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/08_decorators/decorators1.py)
- [`decorators2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/08_decorators/decorators2.py)
- [`decorators3`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/08_decorators/decorators3.py)

## Further reading

- [Function definitions](https://docs.python.org/3/reference/compound_stmts.html#function-definitions)
- [functools.wraps](https://docs.python.org/3/library/functools.html#functools.wraps)
