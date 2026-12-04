from decimal import InvalidOperation
from operator import gt, lt

from sort_io import parse_number


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def sort_chain(head, key, reverse):
    before = gt if reverse else lt
    sorted_head = None
    sorted_tail = None

    while head is not None:
        node = head
        head = head.next
        node_key = key(node.value)

        if sorted_head is None or before(node_key, key(sorted_head.value)):
            node.next = sorted_head
            sorted_head = node
            if sorted_tail is None:
                sorted_tail = node
            continue

        previous = sorted_head
        while previous.next is not None and not before(node_key, key(previous.next.value)):
            previous = previous.next
        node.next = previous.next
        previous.next = node
        if node.next is None:
            sorted_tail = node

    return sorted_head, sorted_tail


def run_list(values):
    try:
        initial = input("Введите числа через пробел: ")
        for value in map(parse_number, initial.split()):
            values.append(value)
    except EOFError:
        return
    except (InvalidOperation, ValueError):
        print("Ошибка: введите вещественные числа")
        return

    print("1 — добавить по индексу, 2 — удалить по индексу, 3 — по возрастанию,")
    print("4 — по убыванию, 5 — показать список, 0 — выход. Индексы начинаются с 0.")
    while True:
        try:
            command = input("Команда: ").strip()
            if command == "0":
                return
            if command == "1":
                index = int(input("Индекс: "))
                value = parse_number(input("Число: ").strip())
                values.insert(index, value)
            elif command == "2":
                values.remove(int(input("Индекс: ")))
            elif command in ("3", "4"):
                values.sort(reverse=command == "4")
            elif command != "5":
                print("Неизвестная команда")
                continue
            print(*values)
        except EOFError:
            return
        except IndexError:
            print("Индекс за пределами списка")
        except (InvalidOperation, ValueError):
            print("Ошибка: проверьте введённое число или индекс")
