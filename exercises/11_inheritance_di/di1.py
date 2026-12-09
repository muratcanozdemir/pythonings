"""Dependency injection with a Protocol.

`DataService` is welded to the network. Let the constructor accept any callable
that takes a URL and returns text, defaulting to `default_fetcher`. Describe that
shape with a `typing.Protocol` called `Fetcher`.
https://docs.python.org/3/library/typing.html#typing.Protocol
"""


def default_fetcher(url: str) -> str:
    return "real data from " + url


class DataService:
    def get_data(self, url: str) -> str:
        return default_fetcher(url).upper()
