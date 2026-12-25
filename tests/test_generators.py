import pytest

from algorithms.generators import (
    random_array,
    sorted_array,
    reversed_array,
    nearly_sorted_array,
    duplicates_array
)


GENERATORS = [
    random_array,
    sorted_array,
    reversed_array,
    nearly_sorted_array,
    duplicates_array
]


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("n", [0, 1, 10, 100])
def test_size(generator, n):
    """Проверяет размер сгенерированного массива."""
    assert len(generator(n)) == n


@pytest.mark.parametrize("generator", GENERATORS)
def test_negative_size(generator):
    """Проверяет обработку отрицательного размера."""
    with pytest.raises(ValueError):
        generator(-1)


@pytest.mark.parametrize("generator", GENERATORS)
def test_invalid_type(generator):
    """Проверяет обработку неправильного типа размера."""
    with pytest.raises(TypeError):
        generator("10")


@pytest.mark.parametrize(
    "generator",
    [
        random_array,
        nearly_sorted_array,
        duplicates_array
    ]
)
def test_same_seed(generator):
    """Проверяет воспроизводимость генерации."""
    assert generator(100, 67) == generator(100, 67)


@pytest.mark.parametrize(
    "generator",
    [
        random_array,
        nearly_sorted_array,
        duplicates_array
    ]
)
def test_different_seed(generator):
    """Проверяет различие результатов с разными seed."""
    assert generator(100, 67) != generator(100, 43)


def test_sorted_array():
    """Проверяет генерацию отсортированного массива."""
    assert sorted_array(5) == [0, 1, 2, 3, 4]


def test_reversed_array():
    """Проверяет генерацию обратного массива."""
    assert reversed_array(5) == [4, 3, 2, 1, 0]


def test_duplicates_array():
    """Проверяет ограниченное количество разных значений."""
    array = duplicates_array(100, 67)

    assert len(set(array)) <= 5


def test_nearly_sorted_array():
    """Проверяет сохранение элементов при перемешивании."""
    array = nearly_sorted_array(100, 67)

    assert sorted(array) == list(range(100))