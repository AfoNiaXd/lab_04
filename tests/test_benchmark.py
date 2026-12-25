import csv

from algorithms.benchmark import (
    measure,
    run_benchmark,
    write_csv
)


def test_independent_inputs():
    """Проверяет независимость массивов для каждого запуска."""
    array = [3, 2, 1]
    inputs = []

    def sorting(data):
        inputs.append(data)
        assert data == [3, 2, 1]
        data.reverse()
        return data

    measure(sorting, array, repeats=5)

    assert len(inputs) == 5
    assert len({id(data) for data in inputs}) == 5
    assert array == [3, 2, 1]


def test_benchmark():
    """Проверяет количество результатов измерений."""
    results = run_benchmark(
        sizes=(10, 20),
        repeats=5,
        seed=67
    )

    assert len(results) == 20

    for result in results:
        assert result["Количество повторов"] == 5


def test_write_csv(tmp_path):
    """Проверяет создание CSV-отчёта."""
    filename = tmp_path / "benchmark.csv"

    results = [{"Алгоритм": "Heap sort", "Размер": 100}]
    write_csv(results, filename)

    with open(
        filename, encoding="utf-8-sig", newline=""
    ) as file:
        data = list(csv.DictReader(file))

    assert len(data) == 1
    assert data[0]["Алгоритм"] == "Heap sort"
    assert data[0]["Размер"] == "100"