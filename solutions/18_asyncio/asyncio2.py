import asyncio


async def run_all(jobs):
    """`jobs` are coroutine functions that take no arguments."""
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(job()) for job in jobs]
    return [task.result() for task in tasks]
