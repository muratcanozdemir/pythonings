def make_multipliers(n):
    return [lambda x, factor=i: x * factor for i in range(n)]
