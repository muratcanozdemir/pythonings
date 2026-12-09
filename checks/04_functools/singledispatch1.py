def test_builtin_types(ex):
    assert ex.describe(True) == "yes"
    assert ex.describe(7) == "the number 7"
    assert ex.describe([1, 2]) == "a list of 2"
    assert ex.describe(3.5) == "something else"


def test_is_extensible(ex):
    assert hasattr(ex.describe, "register"), "use singledispatch"

    class Point:
        pass

    ex.describe.register(Point, lambda value: "a point")
    assert ex.describe(Point()) == "a point"
