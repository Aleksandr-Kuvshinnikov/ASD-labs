from sort_io import run_sort


def shell_sort(values):
    gap = len(values) // 2
    while gap:
        for index in range(gap, len(values)):
            value = values[index]
            position = index
            while position >= gap and values[position - gap] > value:
                values[position] = values[position - gap]
                position -= gap
            values[position] = value
        gap //= 2


if __name__ == "__main__":
    run_sort(shell_sort)
