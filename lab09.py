from sort_io import run_sort


def sift_down(values, root, stop):
    while 2 * root + 1 < stop:
        child = 2 * root + 1
        if child + 1 < stop and values[child + 1] > values[child]:
            child += 1
        if values[root] >= values[child]:
            break
        values[root], values[child] = values[child], values[root]
        root = child


def heap_sort(values):
    for root in range(len(values) // 2 - 1, -1, -1):
        sift_down(values, root, len(values))
    for stop in range(len(values) - 1, 0, -1):
        values[0], values[stop] = values[stop], values[0]
        sift_down(values, 0, stop)


if __name__ == "__main__":
    run_sort(heap_sort)
