import asyncio


def test_concurrent_and_ordered(ex):
    async def main():
        barrier = asyncio.Barrier(3)

        async def download(name):
            await barrier.wait()  # only passes if all three are in flight
            return name.upper()

        async with asyncio.timeout(5):
            return await ex.download_all(["a", "b", "c"], download)

    assert asyncio.run(main()) == ["A", "B", "C"]
