"""Односвязный список и функции для работы с ним."""

from typing import Any


class Node:
    """Узел односвязного списка: значение и ссылка на следующий узел."""

    def __init__(self, value: Any, next: "Node | None" = None):
        self.value = value
        self.next = next


def ll_from_list(values: list) -> Node | None:
    """Создать связный список из обычного списка."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def ll_to_list(head: Node | None) -> list:
    """Вернуть значения узлов в виде обычного списка."""
    result = []
    current = head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result


def ll_length(head: Node | None) -> int:
    """Посчитать количество узлов."""
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count


def ll_prepend(head: Node | None, value: Any) -> Node:
    """Добавить значение в начало и вернуть новую голову списка. O(1)."""
    return Node(value, head)


def ll_append(head: Node | None, value: Any) -> Node:
    """Добавить значение в конец и вернуть голову списка. O(n)."""
    new_node = Node(value)
    if head is None:
        return new_node

    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    """Вставить значение по индексу от 0 до длины включительно."""
    if idx < 0:
        raise IndexError("linked list index out of range")

    if idx == 0:
        return ll_prepend(head, value)

    current = head
    for _ in range(idx - 1):
        if current is None:
            raise IndexError("linked list index out of range")
        current = current.next

    if current is None:
        raise IndexError("linked list index out of range")

    current.next = Node(value, current.next)
    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    """Удалить первое вхождение value; если значения нет, вызвать ValueError."""
    if head is None:
        raise ValueError(f"{value!r} is not in linked list")

    if head.value == value:
        return head.next

    previous = head
    current = head.next
    while current is not None:
        if current.value == value:
            previous.next = current.next
            return head
        previous = current
        current = current.next

    raise ValueError(f"{value!r} is not in linked list")


def ll_reverse(head: Node | None) -> Node | None:
    """Развернуть ссылки списка на месте и вернуть новую голову. O(n)."""
    previous = None
    current = head

    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


def ll_repr(head: Node | None) -> str:
    """Получить строку вида [1] -> [2] -> None."""
    parts = []
    current = head
    while current is not None:
        parts.append(f"[{current.value}]")
        current = current.next
    parts.append("None")
    return " -> ".join(parts)


def _demo() -> None:
    """Пример основных операций для запуска через python -m."""
    head = ll_from_list([1, 2, 3])
    print("Исходный список:", ll_repr(head))
    print("Длина:", ll_length(head))

    head = ll_prepend(head, 0)
    head = ll_append(head, 4)
    head = ll_insert(head, 2, 99)
    print("После prepend, append и insert:", ll_repr(head))

    head = ll_remove(head, 99)
    print("После remove:", ll_repr(head))
    print("Как обычный list:", ll_to_list(head))

    head = ll_reverse(head)
    print("После reverse:", ll_repr(head))


if __name__ == "__main__":
    _demo()
