import random

import pytest

from algorithms.sorting import selection_sort, heap_sort


@pytest.mark.parametrize(
    "function", [selection_sort, heap_sort]
)
@pytest.mark.parametrize(
    "array",
    [
        [],
        [1],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [5, 5, 5, 5],
        [3, 1, 3, 2, 1],
        [-5, -1, -10, 0, 4],
        [8, 2, 1, 5, 7]
    ]
)
def test_sorting(function, array):
    """Проверяет правильность сортировки."""
    assert function(array) == sorted(array)


@pytest.mark.parametrize(
    "function", [selection_sort, heap_sort]
)
def test_original_array(function):
    """Проверяет сохранение исходного массива."""
    array = [4, 2, 1, 3]
    original = array.copy()

    result = function(array)

    assert array == original
    assert result is not array


@pytest.mark.parametrize(
    "function", [selection_sort, heap_sort]
)
def test_random_array(function):
    """Сравнивает сортировку с эталонной функцией."""
    rng = random.Random(67)

    for i in range(10):
        array = [
            rng.randint(-100, 100)
            for j in range(100)
        ]

        assert function(array) == sorted(array)


@pytest.mark.parametrize(
    "function", [selection_sort, heap_sort]
)
def test_invalid_elements(function):
    """Проверяет ошибку сравнения несовместимых типов."""
    with pytest.raises(TypeError):
        function([1, "строка"])