"""Structural pattern matching on sequences and mappings.

Rewrite `run` with `match`. Commands are:
  ("move", x, y)         -> "moving to x,y"
  ("say", word, ...)     -> the words joined by spaces (at least one)
  {"op": "quit"}         -> "bye"
Anything else         -> "unknown"
https://docs.python.org/3/tutorial/controlflow.html#match-statements
"""


def run(command):
    if command[0] == "move":
        return f"moving to {command[1]},{command[2]}"
    if command[0] == "say":
        return " ".join(command[1:])
    if command["op"] == "quit":
        return "bye"
    return "unknown"
