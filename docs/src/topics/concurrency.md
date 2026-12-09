# Threads and subprocesses

Threads suit work that waits: network, disk, other processes. `concurrent.futures`
gives you a pool and result objects, so you rarely need to manage threads.

Any read-modify-write on shared data needs a `threading.Lock`. Do not count on
the global interpreter lock for this, particularly since Python 3.14 supports a
free-threaded build without it.

For external programs use `subprocess.run` with a list of arguments and
`check=True`. `shell=True` with data you did not write is an injection hole.

## Exercises

- [`subprocess1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/17_concurrency/subprocess1.py)
- [`threads1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/17_concurrency/threads1.py)
- [`threads2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/17_concurrency/threads2.py)

## Further reading

- [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)
- [subprocess](https://docs.python.org/3/library/subprocess.html)
- [Free threading](https://docs.python.org/3/howto/free-threading-python.html)
