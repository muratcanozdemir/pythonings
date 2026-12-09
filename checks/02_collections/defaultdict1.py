from collections import defaultdict


def test_groups(ex):
    groups = ex.by_initial(["apple", "", "bob", "avocado"])
    assert groups == {"a": ["apple", "avocado"], "b": ["bob"]}
    assert isinstance(groups, defaultdict)
    assert groups["z"] == []
