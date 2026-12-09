"""Generics with the type parameter syntax.

Make `first` and `Stack` generic, so that mypy knows what comes out is what went
in. Use `def f[T](...)` and `class C[T]`, not TypeVar. The file must pass
`mypy --strict`, including the code in `demo`.
https://docs.python.org/3/reference/compound_stmts.html#type-params
"""

from collections.abc import Sequence


def first(items: Sequence[object]) -> object:
    return items[0]


class Stack:
    def __init__(self) -> None:
        self.items: list[object] = []

    def push(self, item: object) -> None:
        self.items.append(item)

    def pop(self) -> object:
        return self.items.pop()


def demo() -> int:
    stack = Stack()
    stack.push(first([1, 2]))
    return stack.pop() + 1
