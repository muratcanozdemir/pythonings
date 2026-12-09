from collections.abc import Iterable


def index_by_length(words: Iterable[str]) -> dict[int, list[str]]:
    index: dict[int, list[str]] = {}
    for word in words:
        index.setdefault(len(word), []).append(word)
    return index


def longest(words: Iterable[str]) -> str | None:
    index = index_by_length(words)
    if not index:
        return None
    return index[max(index)][0]
