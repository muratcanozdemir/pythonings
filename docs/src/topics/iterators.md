# Iterators and itertools

An *iterable* can produce an *iterator*, and an iterator hands out one item at a
time until it is exhausted. Code written against that protocol works on lists,
files, generators and endless streams alike. Code that calls `len()` or indexes
does not.

The `itertools` module covers the patterns that otherwise become index
arithmetic:

```python
from itertools import chain, groupby, zip_longest

list(chain("ab", "cd"))                    # ['a', 'b', 'c', 'd']
list(zip_longest("abc", "x", fillvalue="-"))
[(key, len(list(group))) for key, group in groupby("aaabccd")]
```

An iterator can only be consumed once. If you need two passes, build a list or
use `itertools.tee`.

## Exercises

- [`itertools1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/01_iterators/itertools1.py)
- [`itertools2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/01_iterators/itertools2.py)
- [`itertools3`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/01_iterators/itertools3.py)

## Further reading

- [itertools](https://docs.python.org/3/library/itertools.html)
- [Iterator types](https://docs.python.org/3/library/stdtypes.html#iterator-types)
