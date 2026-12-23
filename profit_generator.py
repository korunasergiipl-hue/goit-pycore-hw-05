import re
from typing import Callable, Generator


def generate_numbers(text: str) -> Generator[float, None, None]:
    """Шукає в тексті окремі дійсні числа (з крапкою) і повертає їх як генератор."""
    # (?<!\S) та (?!\S) гарантують, що число відокремлене пробілами/початком/кінцем рядка.
    # (?:\d+\.\d+) знаходить лише дробові числа з крапкою (наприклад, 20.12 або 5.5).
    # (?=[.,!?;:]?(?:\s|$)) дозволяє крапку пунктуації в кінці числа (наприклад, "5.5."),
    # але відкидає "20.2and", "333.", "2" та "or4.4".
    pattern = re.compile(r"(?<!\S)(\d+\.\d+)(?=[.,!?;:]?(?:\s|$))")

    for match in pattern.finditer(text):
        yield float(match.group(1))


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """Підсумовує всі дійсні числа, отримані з генератора func(text)."""
    return sum(func(text))


if __name__ == "__main__":
    text = "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 or4.4 and 5.5."
    total_income = sum_profit(text, generate_numbers)
    print(f"Загальна сума: {total_income}")