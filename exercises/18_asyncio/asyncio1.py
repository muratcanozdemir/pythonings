"""Await things together.

The downloads are awaited one at a time. Run them concurrently and keep the
results in the order of `names`.
https://docs.python.org/3/library/asyncio-task.html#asyncio.gather
"""


async def download_all(names, download):
    results = []
    for name in names:
        results.append(await download(name))
    return results
