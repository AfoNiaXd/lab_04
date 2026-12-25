import pytest

from algorithms.recurrence import (
    fibonacci_iterative,
    fibonacci_recursive
)


@pytest.mark.parametrize(
    "function",
    [fibonacci_iterative, fibonacci_recursive]
)
@pytest.mark.parametrize(
    "n, expected",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (5, 5),
        (10, 55),
        (15, 610)
    ]
)
def test_fibonacci(function, n, expected):
    """Проверяет вычисление чисел Фибоначчи."""
    assert function(n) == expected


@pytest.mark.parametrize(
    "function",
    [fibonacci_iterative, fibonacci_recursive]
)
def test_negative(function):
    """Проверяет обработку отрицательного аргумента."""
    with pytest.raises(ValueError):
        function(-1)


@pytest.mark.parametrize(
    "function",
    [fibonacci_iterative, fibonacci_recursive]
)
@pytest.mark.parametrize("value", [1.5, "5", None, True])
def test_invalid_type(function, value):
    """Проверяет обработку неправильного типа."""
    with pytest.raises(TypeError):
        function(value)