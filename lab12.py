import sys
from contextlib import ExitStack
from decimal import InvalidOperation
from heapq import merge
from itertools import islice
from tempfile import TemporaryFile

from sort_io import parse_number


def read_numbers(stream):
    remaining = ""
    while block := stream.read(65536):
        pieces = (remaining + block).split()
        remaining = pieces.pop() if not block[-1].isspace() and pieces else ""
        yield from map(parse_number, pieces)
    if remaining:
        yield parse_number(remaining)


def read_run(stream, length):
    for _ in range(length):
        yield parse_number(stream.readline())


def write_run(stream, length, values):
    stream.write(f"{length}\n")
    for value in values:
        stream.write(f"{value}\n")


def polyphase_sort(values, run_size=4096):
    if run_size < 1:
        raise ValueError("Размер серии должен быть положительным")
    values = iter(values)
    with ExitStack() as stack:
        spool = stack.enter_context(TemporaryFile(mode="w+t", encoding="ascii"))
        total_runs = 0
        while chunk := list(islice(values, run_size)):
            chunk.sort()
            write_run(spool, len(chunk), chunk)
            total_runs += 1
        if total_runs == 0:
            return
        spool.seek(0)
        if total_runs == 1:
            yield from read_run(spool, int(spool.readline()))
            return

        first, second = 1, 1
        while first + second < total_runs:
            first, second = first + second, first
        dummy_count = first + second - total_runs

        tapes = [
            stack.enter_context(TemporaryFile(mode="w+t", encoding="ascii"))
            for _ in range(3)
        ]
        counts = [first, second, 0]
        for index in (0, 1):
            tape = tapes[index]
            padding = dummy_count if index == 0 else 0
            for _ in range(padding):
                write_run(tape, 0, ())
            for _ in range(counts[index] - padding):
                length = int(spool.readline())
                write_run(tape, length, read_run(spool, length))
            tape.seek(0)
        spool.close()

        left, right, output = 0, 1, 2
        while counts[left] and counts[right]:
            runs_to_merge = min(counts[left], counts[right])
            destination = tapes[output]
            destination.seek(0)
            destination.truncate()
            for _ in range(runs_to_merge):
                left_length = int(tapes[left].readline())
                right_length = int(tapes[right].readline())
                merged = merge(
                    read_run(tapes[left], left_length),
                    read_run(tapes[right], right_length),
                )
                write_run(destination, left_length + right_length, merged)
            destination.seek(0)
            counts[left] -= runs_to_merge
            counts[right] -= runs_to_merge
            counts[output] = runs_to_merge
            if counts[left] == 0:
                left, output = output, left
            else:
                right, output = output, right

        result = tapes[left if counts[left] else right]
        yield from read_run(result, int(result.readline()))


def main():
    try:
        separator = ""
        for value in polyphase_sort(read_numbers(sys.stdin)):
            sys.stdout.write(f"{separator}{value}")
            separator = " "
        print()
    except (InvalidOperation, ValueError):
        print("Ошибка: введите числа через пробел или перевод строки", file=sys.stderr)


if __name__ == "__main__":
    main()
