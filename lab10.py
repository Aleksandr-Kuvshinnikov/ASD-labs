from sort_io import run_sort


def merge_runs(left, right):
    first = iter(left)
    second = iter(right)
    left_value = next(first, None)
    right_value = next(second, None)
    while left_value is not None and right_value is not None:
        if left_value <= right_value:
            yield left_value
            left_value = next(first, None)
        else:
            yield right_value
            right_value = next(second, None)
    if left_value is not None:
        yield left_value
        yield from first
    elif right_value is not None:
        yield right_value
        yield from second


def merge_sort(values):
    width = 1
    while width < len(values):
        for start in range(0, len(values), 2 * width):
            middle = start + width
            end = middle + width
            values[start:end] = merge_runs(values[start:middle], values[middle:end])
        width *= 2


if __name__ == "__main__":
    run_sort(merge_sort)
