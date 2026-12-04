from sort_io import run_sort


def insertion_sort(values):
    for index in range(1, len(values)):
        value = values[index]
        position = index
        while position > 0 and values[position - 1] > value:
            values[position] = values[position - 1]
            position -= 1
        values[position] = value


if __name__ == "__main__":
    run_sort(insertion_sort)
