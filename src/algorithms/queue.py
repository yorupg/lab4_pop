from typing import Any

from algorithms.errors import EmptyQueueError


class Queue:
    """класс очереди"""

    def __init__(self) -> None:
        """инициализация пустой очереди"""
        self.queue: list[Any] = []

    def enqueue(self, element: Any) -> None:
        """добавление элемента в конец очереди"""
        self.queue.append(element)

    def dequeue(self) -> Any:
        """извлечение из очереди первого элемента с удалением"""
        if len(self.queue) == 0:
            raise EmptyQueueError

        return self.queue.pop(0)

    def peek(self) -> Any:
        """просмотр первого элемента без удаления"""
        if len(self.queue) == 0:
            raise EmptyQueueError

        return self.queue[0]

    def __len__(self) -> int:
        """подсчет количества элементов очереди"""
        return len(self.queue)

    def __bool__(self) -> bool:
        """проверка очереди на пустоту"""
        return bool(self.queue)
