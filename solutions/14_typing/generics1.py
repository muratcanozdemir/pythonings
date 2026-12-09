from collections.abc import Sequence


def first[T](items: Sequence[T]) -> T:
    return items[0]


class Stack[T]:
    def __init__(self) -> None:
        self.items: list[T] = []

    def push(self, item: T) -> None:
        self.items.append(item)

    def pop(self) -> T:
        return self.items.pop()


def demo() -> int:
    stack = Stack[int]()
    stack.push(first([1, 2]))
    return stack.pop() + 1
