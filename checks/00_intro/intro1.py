def test_greets_by_name(ex):
    assert ex.greet("Ada") == "Hello, Ada!"
    assert ex.greet("Guido") == "Hello, Guido!"
