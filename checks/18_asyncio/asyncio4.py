import asyncio


def test_limit(ex):
    running = peak = 0

    def job(n):
        async def run():
            nonlocal running, peak
            running += 1
            peak = max(peak, running)
            await asyncio.sleep(0.01)
            running -= 1
            return n

        return run

    assert asyncio.run(ex.bounded_gather([job(n) for n in range(10)], 3)) == list(range(10))
    assert peak == 3
