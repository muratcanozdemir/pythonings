"""An endless stream of primes.

`primes` builds a list up to a limit. Turn it into a generator that takes no
argument and yields primes forever; the caller decides when to stop.
https://docs.python.org/3/howto/functional.html#generators
"""


def primes(n):
    found = []
    for x in range(2, n):
        if all(x % p for p in found):
            found.append(x)
    return found
