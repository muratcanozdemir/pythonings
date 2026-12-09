"""Say what you are building, not how to loop.

Rewrite each function as a single comprehension.
https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
"""


def squares_until(n):
    result = []
    i = 0
    while i < n:
        result.append(i * i)
        i += 1
    return result


def unique_letters(words):
    letters = set()
    for word in words:
        for char in word:
            letters.add(char)
    return letters


def invert(mapping):
    result = {}
    for key, value in mapping.items():
        result[value] = key
    return result
