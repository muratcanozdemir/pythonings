import ast

from helpers import contains, references


def test_result(ex):
    assert ex.find_triples(2) == [(0, 0, 2), (0, 1, 1), (0, 2, 0), (1, 0, 1), (1, 1, 0), (2, 0, 0)]
    assert all(sum(triple) == 5 for triple in ex.find_triples(5))


def test_uses_product(ex):
    assert "product" in references(ex, "find_triples"), "use itertools.product"
    assert not contains(ex, "find_triples", ast.For), "no for statements needed"
