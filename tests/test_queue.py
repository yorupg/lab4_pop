import pytest

from algorithms.errors import EmptyQueueError
from algorithms.queue import Queue


def test_empty_queue():
    queue = Queue()

    assert len(queue) == 0
    assert not queue


def test_enqueue():
    queue = Queue()
    queue.enqueue(5)

    assert len(queue) == 1
    assert queue.peek() == 5


def test_dequeue():
    queue = Queue()
    queue.enqueue(5)

    assert queue.dequeue() == 5
    assert len(queue) == 0


def test_fifo():
    queue = Queue()
    arr1 = [10, 20, 30, 40]

    for element in arr1:
        queue.enqueue(element)

    for element in arr1:
        assert queue.dequeue() == element

    assert not queue


def test_peek():
    queue = Queue()
    arr2 = [10, 20, 30]

    for element in arr2:
        queue.enqueue(element)

    assert queue.peek() == arr2[0]


def test_queue_length():
    queue = Queue()
    arr3 = [1, 2, 3, 4]

    for element in arr3:
        queue.enqueue(element)

    assert len(queue) == len(arr3)

    queue.dequeue()

    assert len(queue) == len(arr3) - 1


def test_queue_bool():
    queue = Queue()

    assert bool(queue) is False

    queue.enqueue(0)

    assert bool(queue) is True

    queue.dequeue()

    assert bool(queue) is False


def test_empty_dequeue():
    queue = Queue()

    with pytest.raises(EmptyQueueError):
        queue.dequeue()


def test_empty_peek():
    queue = Queue()

    with pytest.raises(EmptyQueueError):
        queue.peek()


def test_repeated_elements():
    queue = Queue()
    arr5 = [5, 5, 5, 5]

    for element in arr5:
        queue.enqueue(element)

    assert len(queue) == len(arr5)

    for element in arr5:
        assert queue.dequeue() == element

    assert not queue


def test_repeated_peek():
    queue = Queue()
    arr6 = [10, 20, 30]

    for element in arr6:
        queue.enqueue(element)

    for i in range(5):
        assert queue.peek() == arr6[0]

    assert len(queue) == len(arr6)
