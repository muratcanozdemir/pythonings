import asyncio


def test_fast(ex):
    async def quick():
        return "done"

    assert asyncio.run(ex.with_deadline(quick, 1)) == "done"


def test_slow_is_cancelled(ex):
    cancelled = []

    async def slow():
        try:
            await asyncio.sleep(2)
        except asyncio.CancelledError:
            cancelled.append(True)
            raise

    assert asyncio.run(ex.with_deadline(slow, 0.05, "late")) == "late"
    assert cancelled == [True]
