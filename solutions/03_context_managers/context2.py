from contextlib import contextmanager


@contextmanager
def temporary_setting(settings: dict, key, value):
    existed = key in settings
    old = settings.get(key)
    settings[key] = value
    try:
        yield settings
    finally:
        if existed:
            settings[key] = old
        else:
            del settings[key]
