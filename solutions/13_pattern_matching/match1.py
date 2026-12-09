def run(command):
    match command:
        case ("move", x, y):
            return f"moving to {x},{y}"
        case ("say", first, *rest):
            return " ".join([first, *rest])
        case {"op": "quit"}:
            return "bye"
        case _:
            return "unknown"
