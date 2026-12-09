def squares_until(n):
    return [i * i for i in range(n)]


def unique_letters(words):
    return {char for word in words for char in word}


def invert(mapping):
    return {value: key for key, value in mapping.items()}
