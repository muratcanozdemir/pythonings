# functools

`functools` is about functions that take or return functions.

* `cache` and `lru_cache` remember results. Arguments must be hashable.
* `partial` fixes some arguments in advance.
* `singledispatch` picks an implementation from the type of the first argument.
* `cached_property` computes an attribute once per instance.
* `reduce` folds an iterable into one value; `sum`, `max` and `math.prod` are
  clearer when they fit.

```python
from functools import reduce
from operator import or_

reduce(or_, [{1}, {2}, {1, 3}], set())    # {1, 2, 3}
```

A cache on a method keeps every instance it has seen alive. Prefer
`cached_property`, or cache a module-level function.

## Exercises

- [`cache1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/04_functools/cache1.py)
- [`partial1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/04_functools/partial1.py)
- [`singledispatch1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/04_functools/singledispatch1.py)
- [`cachedproperty1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/04_functools/cachedproperty1.py)

## Further reading

- [functools](https://docs.python.org/3/library/functools.html)
