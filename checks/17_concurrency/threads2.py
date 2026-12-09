import threading


def test_concurrent_with_errors(ex):
    barrier = threading.Barrier(3, timeout=5)

    def fetch(url):
        barrier.wait()  # only passes if all three run at the same time
        if url == "bad":
            raise OSError("unreachable")
        return url.upper()

    results, errors = ex.fetch_all(["a", "bad", "b"], fetch)
    assert results == {"a": "A", "b": "B"}
    assert list(errors) == ["bad"]
    assert isinstance(errors["bad"], OSError)
