from collections.abc import Iterable, Iterator
from typing import TypeVar,Generic

T = TypeVar('T')

class Stack(Generic[T], Iterator):
    def __init__(self, initial: Iterable[T] = ()) -> None:
        self._items: list[T] = list(initial)
        self._iter_idx: int = 0

    def push(self, item: T) -> None:
        self._items.append(item)

    def is_empty(self) -> bool:
        return not self._items

    def pop(self) -> T:
        self.check_is_empty()
        return self._items.pop()

    def check_is_empty(self) -> bool:
        if self.is_empty():
            raise IndexError('Stack is empty')

    def peek(self) -> T:
        self.check_is_empty()
        return self._items[-1]

    def __iter__(self) -> "Stack[T]":
        self._iter_idx = len(self._items) -1
        return self

    def __next__(self) -> T:
        if self.is_empty():
            raise StopIteration
        self._iter_idx -= 1
        return self._items[self._iter_idx + 1]

class IntStack(Stack[int]):
    pass

def main() -> None:
    number_stack = IntStack([1,2,3])
    number_stack.push(4)
    number_stack.push(5)
    print(number_stack)
    for idx, num in enumerate(number_stack):
        print(idx, num)
    print(number_stack)
    number_stack.push(7)
    print(number_stack)
    for idx, num in enumerate(number_stack):
        print(idx, num)

if __name__ == '__main__':
    main()