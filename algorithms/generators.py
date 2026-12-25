import random


def validate_size(n: int) -> None:
    """Проверяет корректность размера массива."""
    if type(n) is not int:
        raise TypeError("Размер должен быть целым числом")

    if n < 0:
        raise ValueError("Размер не может быть отрицательным")


def random_array(n: int, seed: int | None = None) -> list[int]:
    """Создаёт массив случайных целых чисел."""
    validate_size(n)
    rng = random.Random(seed)

    return [rng.randint(-1000, 1000) for i in range(n)]


def sorted_array(n: int) -> list[int]:
    """Создаёт массив, отсортированный по возрастанию."""
    validate_size(n)

    return list(range(n))


def reversed_array(n: int) -> list[int]:
    """Создаёт массив, отсортированный по убыванию."""
    validate_size(n)

    return list(range(n - 1, -1, -1))


def nearly_sorted_array(
    n: int, seed: int | None = None
) -> list[int]:
    """Создаёт почти отсортированный массив."""
    validate_size(n)
    rng = random.Random(seed)
    array = sorted_array(n)

    if n < 2:
        return array

    for k in range(max(1, n // 10)):
        i, j = rng.sample(range(n), 2)
        array[i], array[j] = array[j], array[i]

    return array


def duplicates_array(
    n: int, seed: int | None = None
) -> list[int]:
    """Создаёт массив с большим количеством дубликатов."""
    validate_size(n)
    rng = random.Random(seed)

    return [rng.randint(0, 4) for i in range(n)]