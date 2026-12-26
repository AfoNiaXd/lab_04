def validate_fibonacci(n: int) -> None:
    if type(n) is not int:
        raise TypeError("Аргумент должен быть числом")

    if n < 0:
        raise ValueError("Аргумент не должен быть отрицательным")


def fibonacci_iterative(n: int) -> int:
    validate_fibonacci(n)
    a, b = 0, 1

    for i in range(n):
        a, b = b, a + b

    return a


def fibonacci_recursive(n: int) -> int:
    validate_fibonacci(n)

    if n < 2:
        return n

    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)