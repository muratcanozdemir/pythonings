import asyncio
from collections.abc import Awaitable, Callable, Iterable


async def crawl(
    urls: Iterable[str], fetch: Callable[[str], Awaitable[str]], limit: int
) -> tuple[dict[str, str], dict[str, OSError]]:
    pages: dict[str, str] = {}
    errors: dict[str, OSError] = {}
    semaphore = asyncio.Semaphore(limit)

    async def visit(url: str) -> None:
        async with semaphore:
            try:
                pages[url] = await fetch(url)
            except OSError as error:
                errors[url] = error

    async with asyncio.TaskGroup() as group:
        for url in urls:
            group.create_task(visit(url))
    return pages, errors
