from typing import Protocol


class Fetcher(Protocol):
    def __call__(self, url: str) -> str: ...


def default_fetcher(url: str) -> str:
    return "real data from " + url


class DataService:
    def __init__(self, fetcher: Fetcher = default_fetcher) -> None:
        self.fetcher = fetcher

    def get_data(self, url: str) -> str:
        return self.fetcher(url).upper()
