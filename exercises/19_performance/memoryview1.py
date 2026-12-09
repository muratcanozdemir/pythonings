"""Slice without copying.

Slicing bytes or a bytearray copies the data. Return views onto the original
buffer instead, and have `zero_out` modify it in place through a view.
https://docs.python.org/3/library/stdtypes.html#memoryview
"""


def prefix(data, n):
    return data[:n]


def zero_out(buffer, start, stop):
    part = buffer[start:stop]
    for i in range(len(part)):
        part[i] = 0
