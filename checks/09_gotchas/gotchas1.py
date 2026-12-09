def test_independent_calls(ex):
    assert ex.append_item(1) == [1]
    assert ex.append_item(2) == [2]


def test_given_list_is_used(ex):
    seq = []
    assert ex.append_item(3, seq) is seq
    assert seq == [3]
