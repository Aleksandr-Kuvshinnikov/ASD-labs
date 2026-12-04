import argparse
import re
import sys
from pathlib import Path


WORD = re.compile(r"[^\W\d_]+")


def hash_word(word):
    value = 0
    for character in word:
        value = (value * 31 + ord(character)) & 0xFFFFFFFFFFFFFFFF
    return value


def run_hash_table(table, default_output):
    parser = argparse.ArgumentParser()
    parser.add_argument("source", nargs="?")
    parser.add_argument("destination", nargs="?", default=default_output)
    parser.add_argument("--encoding", default="utf-8-sig")
    arguments = parser.parse_args()
    try:
        source = Path(arguments.source or input("Введите путь к текстовому файлу: ").strip().strip('"'))
        destination = Path(arguments.destination)
        if destination.exists() and destination.samefile(source):
            raise ValueError("Исходный и результирующий файлы должны различаться")
        with source.open(encoding=arguments.encoding) as file:
            for line in file:
                for match in WORD.finditer(line):
                    table.add(match.group().casefold())
        with destination.open("w", encoding="utf-8") as file:
            for index, word, count in table.entries():
                file.write(f"{index}\t{word}\t{count}\n")
    except (EOFError, LookupError, OSError, ValueError) as error:
        print(f"Ошибка при работе с файлом: {error}", file=sys.stderr)
        return
    print(arguments.destination)
