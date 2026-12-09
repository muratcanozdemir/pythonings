"""Limit concurrency.

Starting a thousand requests at once is rude. Run all jobs concurrently, but never
more than `limit` at the same time, and keep the results in order.
https://docs.python.org/3/library/asyncio-sync.html#asyncio.Semaphore
"""

import asyncio


async def bounded_gather(jobs, limit):
    return await asyncio.gather(*(job() for job in jobs))
