import re
from decimal import Decimal, DecimalException


NUMBER = re.compile(r"(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)")


class Parser:
    def __init__(self, expression):
        self.expression = expression
        self.position = 0

    def peek(self):
        while self.position < len(self.expression) and self.expression[self.position].isspace():
            self.position += 1
        return self.expression[self.position:self.position + 1]

    def parse(self):
        value = self.sum()
        if self.peek() != "=":
            raise ValueError("Ожидался знак «=»")
        self.position += 1
        if self.peek():
            raise ValueError("После знака «=» есть лишние символы")
        return value

    def sum(self):
        value = self.product()
        while (operator := self.peek()) in ("+", "-"):
            self.position += 1
            operand = self.product()
            value = value + operand if operator == "+" else value - operand
        return value

    def product(self):
        value = self.factor()
        while (operator := self.peek()) in ("*", "/"):
            self.position += 1
            operand = self.factor()
            if operator == "*":
                value *= operand
            elif operand == 0:
                raise ValueError("Деление на ноль")
            else:
                value /= operand
        return value

    def factor(self):
        negative = False
        while (character := self.peek()) in ("+", "-"):
            self.position += 1
            if character == "-":
                negative = not negative
        if self.peek() == "(":
            self.position += 1
            value = self.sum()
            if self.peek() != ")":
                raise ValueError("Ожидалась закрывающая скобка")
            self.position += 1
        else:
            match = NUMBER.match(self.expression, self.position)
            if not match:
                raise ValueError("Ожидалось число или открывающая скобка")
            self.position = match.end()
            value = Decimal(match.group())
        return value.copy_negate() if negative else value


if __name__ == "__main__":
    try:
        print(Parser(input("Введите выражение: ")).parse())
    except ValueError as error:
        print(f"Ошибка: {error}")
    except DecimalException:
        print("Ошибка: результат выходит за допустимые пределы")
    except RecursionError:
        print("Ошибка: слишком много вложенных скобок")
