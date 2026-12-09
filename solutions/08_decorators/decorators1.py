import time
from functools import wraps


def timeit(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            print(f"{function.__name__} took {time.perf_counter() - start:.4f}s")

    return wrapper


@timeit
def slow_double(x):
    """Double x, slowly."""
    time.sleep(0.01)
    return x * 2
