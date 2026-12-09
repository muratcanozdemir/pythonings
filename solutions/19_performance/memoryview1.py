def prefix(data, n):
    return memoryview(data)[:n]


def zero_out(buffer, start, stop):
    view = memoryview(buffer)[start:stop]
    view[:] = bytes(len(view))
