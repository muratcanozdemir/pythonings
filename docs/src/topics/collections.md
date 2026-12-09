# Collections

`collections` holds containers shaped for common jobs. Reaching for the right one
removes bookkeeping code and usually changes the performance for the better.

| Type | Use it for |
|---|---|
| `Counter` | tallies and multiset arithmetic |
| `defaultdict` | grouping and accumulating |
| `deque` | queues, and fixed-size windows |
| `ChainMap` | layered settings without copying |

```python
from collections import ChainMap, Counter

Counter("banana") - Counter("ban")        # Counter({'a': 2, 'n': 1})
settings = ChainMap({"debug": True}, {"debug": False, "port": 80})
settings["debug"], settings["port"]       # (True, 80)
```

Note that merely *reading* a missing key from a `defaultdict` inserts it.

## Exercises

- [`counter1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/02_collections/counter1.py)
- [`defaultdict1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/02_collections/defaultdict1.py)
- [`deque1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/02_collections/deque1.py)

## Further reading

- [collections](https://docs.python.org/3/library/collections.html)
