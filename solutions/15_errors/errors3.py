def parse(lines):
    numbers = []
    for number, line in enumerate(lines, start=1):
        try:
            numbers.append(int(line))
        except ValueError as error:
            error.add_note(f"line {number}")
            raise
    return numbers
