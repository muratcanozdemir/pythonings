from collections import defaultdict


def by_initial(words):
    groups = defaultdict(list)
    for word in filter(None, words):
        groups[word[0]].append(word)
    return groups
