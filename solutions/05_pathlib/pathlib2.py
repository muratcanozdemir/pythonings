def uppercase_copy(source):
    target = source.with_suffix(".upper")
    target.write_text(source.read_text(encoding="utf-8").upper(), encoding="utf-8")
    return target
