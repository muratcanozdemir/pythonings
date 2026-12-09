"""Give up in time.

Return the result of `operation()`, or `fallback` if it takes longer than
`seconds`. The slow operation must be cancelled, not abandoned.
https://docs.python.org/3/library/asyncio-task.html#asyncio.timeout
"""


async def with_deadline(operation, seconds, fallback=None):
    return await operation()
