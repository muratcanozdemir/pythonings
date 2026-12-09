import ast

import pytest
from helpers import contains


@pytest.mark.parametrize(
    ("command", "expected"),
    [
        (("move", 1, 2), "moving to 1,2"),
        (["say", "hello", "you"], "hello you"),
        ({"op": "quit", "force": True}, "bye"),
        (("move", 1), "unknown"),
        (("say",), "unknown"),
        ({"op": "dance"}, "unknown"),
        ((), "unknown"),
        (None, "unknown"),
    ],
)
def test_commands(ex, command, expected):
    assert ex.run(command) == expected


def test_uses_match(ex):
    assert contains(ex, "run", ast.Match)
