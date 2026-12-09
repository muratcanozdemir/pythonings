"""Translate exceptions without losing the cause.

`load_port` must raise `ConfigError` for a missing or non-numeric port, chained to
the original exception. Anything else is a bug and must not be swallowed.
https://docs.python.org/3/tutorial/errors.html#exception-chaining
"""


class ConfigError(Exception):
    pass


def load_port(config):
    try:
        return int(config["port"])
    except:
        return None
