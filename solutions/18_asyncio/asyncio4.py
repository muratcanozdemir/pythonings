import asyncio


async def bounded_gather(jobs, limit):
    semaphore = asyncio.Semaphore(limit)

    async def run(job):
        async with semaphore:
            return await job()

    return await asyncio.gather(*map(run, jobs))
