def test_items_are_per_instance(ex):
    first, second = ex.Basket(), ex.Basket()
    first.add("apple")
    assert first.items == ["apple"]
    assert second.items == []


def test_counter_is_shared(ex):
    before = ex.Basket.created
    ex.Basket()
    ex.Basket()
    assert ex.Basket.created == before + 2
