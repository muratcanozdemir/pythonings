from helpers import references


def test_insert(ex):
    values = [1, 3, 5]
    ex.insert_sorted(values, 4)
    ex.insert_sorted(values, 9)
    assert values == [1, 3, 4, 5, 9]
    assert "insort" in references(ex, "insert_sorted")


def test_grades(ex):
    assert [ex.grade(s) for s in (0, 59, 60, 69, 70, 80, 89, 90, 100)] == list("FFDDCBBAA")
    assert references(ex, "grade") & {"bisect", "bisect_right"}
