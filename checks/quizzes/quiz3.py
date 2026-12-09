import asyncio

import pytest
from helpers import mypy_errors


def test_crawl(ex):
    running = peak = 0

    async def fetch(url):
        nonlocal running, peak
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0.01)
        running -= 1
        if url == "bad":
            raise OSError("down")
        return url.upper()

    pages, errors = asyncio.run(ex.crawl(["a", "bad", "b", "c"], fetch, 2))
    assert pages == {"a": "A", "b": "B", "c": "C"}
    assert list(errors) == ["bad"]
    assert peak == 2


def test_bugs_propagate(ex):
    async def fetch(url):
        raise KeyError(url)

    with pytest.raises(ExceptionGroup):
        asyncio.run(ex.crawl(["a"], fetch, 1))


def test_types(target):
    assert not mypy_errors(target), mypy_errors(target)
