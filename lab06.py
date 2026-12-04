from sort_io import run_sort


def selection_sort(values):
    for index in range(len(values) - 1):
        smallest = index
        for candidate in range(index + 1, len(values)):
            if values[candidate] < values[smallest]:
                smallest = candidate
        if smallest != index:
            values[index], values[smallest] = values[smallest], values[index]


if __name__ == "__main__":
    run_sort(selection_sort)
