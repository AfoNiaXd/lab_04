import csv
from statistics import median
from time import perf_counter

from algorithms.sorting import selection_sort, heap_sort
from algorithms.generators import (
    random_array,
    sorted_array,
    reversed_array,
    nearly_sorted_array,
    duplicates_array
)


SIZES = (100, 1000, 10000)
REPEATS = 5
SEED = 67

SORTS = {
    "Selection sort": selection_sort,
    "Heap sort": heap_sort
}

GENERATORS = {
    "Случайный": random_array,
    "Отсортированный": lambda n, seed: sorted_array(n),
    "Обратный": lambda n, seed: reversed_array(n),
    "Почти отсортированный": nearly_sorted_array,
    "С дубликатами": duplicates_array
}


def measure(sort_function, array, repeats=REPEATS) -> float:
    """Возвращает медиану времени выполнения сортировки."""
    times = []

    for i in range(repeats):
        data = array.copy()

        start = perf_counter()
        sort_function(data)
        end = perf_counter()

        times.append(end - start)

    return median(times)


def run_benchmark(
    sizes=SIZES, repeats=REPEATS, seed=SEED
) -> list[dict]:
    """Сравнивает время выполнения сортировок."""
    results = []

    for n in sizes:
        for generator_name, generator in GENERATORS.items():
            array = generator(n, seed)

            for sort_name, sort_function in SORTS.items():
                elapsed = measure(sort_function, array, repeats)

                results.append({
                    "Алгоритм": sort_name,
                    "Тип массива": generator_name,
                    "Размер": n,
                    "Количество повторов": repeats,
                    "Время, с": elapsed
                })

                print(
                    f"{sort_name} | "
                    f"{generator_name} | "
                    f"Размер: {n} | "
                    f"Время: {elapsed:.8f} с"
                )

    return results


def write_csv(results: list[dict], filename: str) -> None:
    """Записывает результаты измерений в CSV-файл."""
    with open(filename, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)


def main() -> None:
    """Запускает измерения и сохраняет результаты."""
    results = run_benchmark()
    write_csv(results, "benchmark.csv")

    print("\nРезультаты сохранены в benchmark.csv")


if __name__ == "__main__":
    main()