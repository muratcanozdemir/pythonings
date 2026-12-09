def test_differences(ex):
    assert ex.differences(iter([1, 4, 9, 16])) == [3, 5, 7]
    assert ex.differences(iter([])) == []


def test_running_max(ex):
    assert ex.running_max(iter([3, 1, 4, 1, 5])) == [3, 3, 4, 4, 5]
