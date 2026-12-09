from itertools import count


def primes():
    found = []
    for x in count(2):
        if all(x % p for p in found):
            found.append(x)
            yield x
