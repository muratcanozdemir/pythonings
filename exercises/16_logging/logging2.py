"""Be a good library citizen.

Use a module-level logger named after the module, never the root logger. Pass the
values as arguments so the message is only formatted if somebody listens.
https://docs.python.org/3/howto/logging.html#advanced-logging-tutorial
"""

import logging


def process(items):
    logging.info(f"processing {items}")
    return len(items)
