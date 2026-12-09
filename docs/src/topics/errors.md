# Errors and exceptions

Catch what you can handle, as narrowly as you can. A bare `except:` also catches
`KeyboardInterrupt` and hides your own bugs.

* `raise New(...) from error` records the cause.
* A bare `raise` re-raises with the original traceback.
* `error.add_note(...)` adds context without changing the type.
* `ExceptionGroup` carries several failures, and `except*` selects from them.

Python 3.14 allows `except KeyError, ValueError:` without parentheses when there
is no `as` clause.

## Exercises

- [`errors1`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/15_errors/errors1.py)
- [`errors2`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/15_errors/errors2.py)
- [`errors3`](https://github.com/muratcanozdemir/pythonings/blob/main/exercises/15_errors/errors3.py)

## Further reading

- [Errors tutorial](https://docs.python.org/3/tutorial/errors.html)
- [Built-in exceptions](https://docs.python.org/3/library/exceptions.html)
