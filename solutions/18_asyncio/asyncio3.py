import asyncio


async def with_deadline(operation, seconds, fallback=None):
    try:
        async with asyncio.timeout(seconds):
            return await operation()
    except TimeoutError:
        return fallback
