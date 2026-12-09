"""Group words by their first letter.

`setdefault` and `if key not in` dances disappear with `collections.defaultdict`.
Return the defaultdict itself, and make it skip empty strings instead of crashing.
https://docs.python.org/3/library/collections.html#collections.defaultdict
"""


def by_initial(words):
    groups = {}
    for word in words:
        if word[0] not in groups:
            groups[word[0]] = []
        groups[word[0]].append(word)
    return groups
