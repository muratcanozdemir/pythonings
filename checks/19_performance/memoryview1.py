def test_prefix_is_a_view(ex):
    data = bytearray(b"abcdef")
    view = ex.prefix(data, 3)
    assert isinstance(view, memoryview)
    data[0] = ord("z")
    assert view.tobytes() == b"zbc"


def test_zero_out_in_place(ex):
    data = bytearray(b"abcdef")
    ex.zero_out(data, 2, 4)
    assert data == bytearray(b"ab\0\0ef")
    ex.zero_out(data, 4, 100)
    assert data == bytearray(b"ab\0\0\0\0")
