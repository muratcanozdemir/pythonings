"""Do not block the event loop.

`work` is an ordinary blocking function. Calling it inside a coroutine freezes
everything else. Run the calls on worker threads instead.
https://docs.python.org/3/library/asyncio-task.html#asyncio.to_thread
"""

import asyncio


async def run_blocking(work, items):
    return [work(item) for item in items]
