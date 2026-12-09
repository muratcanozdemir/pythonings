import asyncio

import pytest


def test_results(ex):
    async def one():
        return 1

    assert asyncio.run(ex.run_all([one, one])) == [1, 1]


def test_siblings_are_cancelled(ex):
    events = []

    async def fails():
        await asyncio.sleep(0)
        raise OSError

    async def slow():
        try:
            await asyncio.sleep(30)
        except asyncio.CancelledError:
            events.append("cancelled")
            raise

    async def main():
        with pytest.raises(ExceptionGroup):
            await ex.run_all([slow, fails])
        assert events == ["cancelled"]

    asyncio.run(main())
