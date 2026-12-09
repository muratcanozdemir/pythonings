def common(a, b):
    wanted = set(b)
    return [x for x in dict.fromkeys(a) if x in wanted]
