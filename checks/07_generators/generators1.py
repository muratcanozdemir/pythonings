import inspect
from itertools import islice


def test_is_a_generator(ex):
    assert inspect.isgeneratorfunction(ex.primes), "use yield"


def test_endless(ex):
    assert list(islice(ex.primes(), 6)) == [2, 3, 5, 7, 11, 13]
