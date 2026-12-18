"""Простые реализации стека, очереди и проверки скобок."""

from collections import deque
from typing import Any


def stack_push(st: list, item: Any) -> None:
    """Добавить item на вершину стека."""
    st.append(item)


def stack_pop(st: list) -> Any:
    """Удалить и вернуть верхний элемент стека."""
    if not st:
        raise IndexError("stack is empty")
    return st.pop()


def stack_peek(st: list) -> Any | None:
    """Вернуть верхний элемент без удаления; для пустого стека вернуть None."""
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """Проверить, пуст ли стек."""
    return len(st) == 0


def queue_enqueue(q: deque, item: Any) -> None:
    """Добавить item в конец очереди."""
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    """Удалить и вернуть первый элемент очереди."""
    if not q:
        raise IndexError("queue is empty")
    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    """Вернуть первый элемент без удаления; для пустой очереди вернуть None."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """Проверить, пуста ли очередь."""
    return len(q) == 0


def is_balanced(s: str) -> bool:
    """Проверить правильность скобок (), [] и {}; другие символы игнорируются."""
    opening = "([{"
    closing = {
        ")": "(",
        "]": "[",
        "}": "{",
    }
    st = []

    for char in s:
        if char in opening:
            st.append(char)
        elif char in closing:
            if not st or st.pop() != closing[char]:
                return False

    return len(st) == 0


def _demo() -> None:
    """Небольшой пример для запуска через python -m."""
    print("СТЕК")
    st = []
    stack_push(st, 10)
    stack_push(st, 20)
    print("После добавления:", st)
    print("Верхний элемент:", stack_peek(st))
    print("Сняли:", stack_pop(st))
    print("Стек теперь:", st)
    print("Стек пуст?", stack_is_empty(st))

    print("\nОЧЕРЕДЬ")
    q = deque()
    queue_enqueue(q, "первый")
    queue_enqueue(q, "второй")
    print("Очередь:", list(q))
    print("Первый элемент:", queue_peek(q))
    print("Извлекли:", queue_dequeue(q))
    print("Очередь теперь:", list(q))

    print("\nПРОВЕРКА СКОБОК")
    examples = ["([]{})", "([)]", "((", "", "сумма(a[0] + b[1])"]
    for example in examples:
        print(f"{example!r}: {is_balanced(example)}")


if __name__ == "__main__":
    _demo()
