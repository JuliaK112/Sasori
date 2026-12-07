"""Простой консольный калькулятор."""


def calculate(first: float, operator: str, second: float) -> float:
    """Выполняет одну из базовых арифметических операций."""
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ZeroDivisionError("Делить на ноль нельзя.")
        return first / second
    raise ValueError("Неизвестная операция. Используй +, -, * или /.")


def main() -> None:
    print("Калькулятор: +, -, *, /")
    try:
        first = float(input("Первое число: "))
        operator = input("Операция: ").strip()
        second = float(input("Второе число: "))
        print(f"Результат: {calculate(first, operator, second):g}")
    except (ValueError, ZeroDivisionError) as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
