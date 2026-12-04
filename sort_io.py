import sys
from decimal import Decimal, InvalidOperation


def parse_number(token):
    value = Decimal(token)
    if not value.is_finite():
        raise ValueError
    return value


def run_sort(sort):
    try:
        data = input() if sys.stdin.isatty() else sys.stdin.read()
        values = [parse_number(token) for token in data.split()]
    except (EOFError, InvalidOperation, ValueError):
        print("Ошибка: введите числа через пробел или перевод строки", file=sys.stderr)
        return
    sort(values)
    print(*values)
