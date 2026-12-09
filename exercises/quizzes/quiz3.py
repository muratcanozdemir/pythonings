"""Quiz 3: asyncio, errors and typing.

Write `crawl(urls, fetch, limit)`:
  * fetch every URL concurrently, at most `limit` at a time
  * return {url: text} for the successes
  * an OSError from one URL must not cancel the others: collect it and return it
    in a second dict, {url: error}
  * any other exception is a bug and must propagate
  * pass `mypy --strict`; `fetch` is an async callable from str to str
"""


async def crawl(urls, fetch, limit):
    pass  # TODO
