from decimal import Decimal

from sort_io import run_sort


def sort_magnitudes(entries):
    if not entries:
        return []
    width = max(len(digits) for _, digits, _ in entries)
    for position in range(width - 1, -1, -1):
        buckets = [[] for _ in range(10)]
        for entry in entries:
            digits = entry[1]
            digit = digits[position] if position < len(digits) else 0
            buckets[digit].append(entry)
        entries = [entry for bucket in buckets for entry in bucket]

    minimum = min(exponent for exponent, _, _ in entries)
    maximum = max(exponent for exponent, _, _ in entries) - minimum
    place = 1
    while place <= maximum:
        buckets = [[] for _ in range(10)]
        for entry in entries:
            digit = (entry[0] - minimum) // place % 10
            buckets[digit].append(entry)
        entries = [entry for bucket in buckets for entry in bucket]
        place *= 10
    return [value for _, _, value in entries]


def radix_sort(values):
    negative = []
    zeros = []
    positive = []
    for value in values:
        if value == 0:
            zeros.append(value)
            continue
        sign, digits, exponent = Decimal(value).as_tuple()
        group = negative if sign else positive
        group.append((exponent + len(digits) - 1, digits, value))
    values[:] = sort_magnitudes(negative)[::-1] + zeros + sort_magnitudes(positive)


if __name__ == "__main__":
    run_sort(radix_sort)
