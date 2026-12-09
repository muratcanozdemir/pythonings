def test_value(ex):
    assert ex.fib(20) == 6765


def test_is_memoized(ex):
    assert hasattr(ex.fib, "cache_info"), "use functools.cache or lru_cache"
    assert ex.fib(200) == 280571172992510140037611932413038677189525
