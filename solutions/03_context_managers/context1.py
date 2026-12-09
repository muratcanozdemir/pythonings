def read_first_line(path):
    with open(path, encoding="utf-8") as file:
        return file.readline().strip()
