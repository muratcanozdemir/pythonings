import asyncio


async def run_blocking(work, items):
    return await asyncio.gather(*(asyncio.to_thread(work, item) for item in items))
