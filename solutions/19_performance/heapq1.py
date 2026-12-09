import heapq


def merged(*streams):
    return heapq.merge(*streams)


def largest(values, n):
    return heapq.nlargest(n, values)
