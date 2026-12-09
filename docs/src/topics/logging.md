# Logging and debugging

Libraries create a logger with `logging.getLogger(__name__)` and never configure
it. The application decides once where messages go:

```python
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
```

Pass values as arguments (`log.info("got %s", item)`) so formatting only happens
when the message is wanted. Inside an `except` block, `log.exception` records the
traceback.

To look around interactively, put `breakpoint()` where you want to stop and run
the file. `python -m pdb script.py` stops on the first line, and
`python -m pdb -p <pid>` attaches to a running process on 3.14.

## Exercises

- [`logging1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/16_logging/logging1.py)
- [`logging2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/16_logging/logging2.py)

## Further reading

- [Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [pdb](https://docs.python.org/3/library/pdb.html)
