# Performance

Choose the data structure first; micro-optimisation rarely recovers from the
wrong one.

| Operation | `list` | better |
|---|---|---|
| membership | O(n) | `set`: O(1) on average |
| pop from the front | O(n) | `deque`: O(1) |
| search in sorted data | O(n) | `bisect`: O(log n) |
| smallest of a changing set | O(n) | `heapq`: O(log n) |

`memoryview` slices a buffer without copying it. Measure with `timeit` and
profile with `cProfile` before and after a change.

## Exercises

- [`bisect1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/19_performance/bisect1.py)
- [`memoryview1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/19_performance/memoryview1.py)
- [`heapq1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/19_performance/heapq1.py)
- [`sets1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/19_performance/sets1.py)

## Further reading

- [bisect](https://docs.python.org/3/library/bisect.html)
- [heapq](https://docs.python.org/3/library/heapq.html)
- [timeit](https://docs.python.org/3/library/timeit.html)
