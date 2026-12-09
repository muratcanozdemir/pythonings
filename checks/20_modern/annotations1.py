def test_undefined_names(ex):
    def build(parts: list[Widget], count: int) -> Gadget: ...  # noqa: F821

    assert ex.annotation_names(build) == {
        "parts": "list[Widget]",
        "count": "int",
        "return": "Gadget",
    }
