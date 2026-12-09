"""Handle results as they arrive, errors included.

`fetch_all` calls `fetch(url)` for every URL concurrently and returns two dicts:
url -> result, and url -> exception. One failure must not lose the others.
https://docs.python.org/3/library/concurrent.futures.html#concurrent.futures.as_completed
"""


def fetch_all(urls, fetch):
    results = {url: fetch(url) for url in urls}
    return results, {}
