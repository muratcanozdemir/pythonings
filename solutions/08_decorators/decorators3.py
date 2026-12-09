COMMANDS = {}


def command(function):
    name = function.__name__.replace("_", "-")
    if name in COMMANDS:
        raise ValueError(f"duplicate command: {name}")
    COMMANDS[name] = function
    return function
