import pytest

from algorithms.structures import PriorityQueue


def test_push():
    """Проверяет добавление элементов."""
    queue = PriorityQueue()

    queue.push("А", 2)
    queue.push("Б", 1)

    assert len(queue) == 2


def test_pop():
    """Проверяет извлечение элементов по приоритету."""
    queue = PriorityQueue()

    queue.push("А", 3)
    queue.push("Б", 1)
    queue.push("В", 2)

    assert queue.pop() == "Б"
    assert queue.pop() == "В"
    assert queue.pop() == "А"


def test_peek():
    """Проверяет просмотр элемента без удаления."""
    queue = PriorityQueue()

    queue.push("А", 3)
    queue.push("Б", 1)

    assert queue.peek() == "Б"
    assert len(queue) == 2


def test_bool():
    """Проверяет логическое значение очереди."""
    queue = PriorityQueue()

    assert not queue

    queue.push("А", 1)

    assert bool(queue)

    queue.pop()

    assert not queue


def test_empty_pop():
    """Проверяет извлечение из пустой очереди."""
    queue = PriorityQueue()

    with pytest.raises(IndexError):
        queue.pop()


def test_empty_peek():
    """Проверяет просмотр пустой очереди."""
    queue = PriorityQueue()

    with pytest.raises(IndexError):
        queue.peek()


def test_equal_priority():
    """Проверяет порядок элементов с равным приоритетом."""
    queue = PriorityQueue()

    queue.push("А", 1)
    queue.push("Б", 1)
    queue.push("В", 1)

    assert queue.pop() == "А"
    assert queue.pop() == "Б"
    assert queue.pop() == "В"


def test_invariant():
    """Проверяет соответствие размера числу элементов."""
    queue = PriorityQueue()

    for i in range(10):
        queue.push(i, i)

        assert len(queue) == i + 1

    for i in range(10):
        queue.pop()

        assert len(queue) == 9 - i