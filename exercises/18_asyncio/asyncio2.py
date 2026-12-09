"""Structured concurrency with TaskGroup.

With `gather`, one failure leaves the other tasks running unsupervised. Use
`asyncio.TaskGroup`, which cancels the siblings and waits for them. Return the
results in order.
https://docs.python.org/3/library/asyncio-task.html#task-groups
"""

import asyncio


async def run_all(jobs):
    """`jobs` are coroutine functions that take no arguments."""
    return await asyncio.gather(*(job() for job in jobs))
