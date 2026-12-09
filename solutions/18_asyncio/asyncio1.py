import asyncio


async def download_all(names, download):
    return await asyncio.gather(*map(download, names))
