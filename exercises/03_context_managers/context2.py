"""Write your own context manager.

`temporary_setting` must set `settings[key]` for the duration of a `with` block
and then restore the previous state, even if the block raises. A key that did not
exist before must not exist afterwards.
https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager
"""

from contextlib import contextmanager


@contextmanager
def temporary_setting(settings: dict, key, value):
    old = settings.get(key)
    settings[key] = value
    yield settings
    settings[key] = old
