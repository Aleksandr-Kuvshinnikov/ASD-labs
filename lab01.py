def is_balanced(expression):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in expression:
        if character in "([{":
            stack.append(character)
        elif character not in pairs or not stack or stack.pop() != pairs[character]:
            return False
    return not stack


if __name__ == "__main__":
    expression = input("Введите строку: ").strip()
    print("Строка существует" if is_balanced(expression) else "Строка не существует")
