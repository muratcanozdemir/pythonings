def test_each_keeps_its_factor(ex):
    assert [function(10) for function in ex.make_multipliers(4)] == [0, 10, 20, 30]
