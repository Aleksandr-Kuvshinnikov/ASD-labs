from sort_io import run_sort


def comb_sort(values):
    gap = len(values)
    swapped = True
    while gap > 1 or swapped:
        gap = max(1, gap * 10 // 13)
        swapped = False
        for left in range(len(values) - gap):
            right = left + gap
            if values[left] > values[right]:
                values[left], values[right] = values[right], values[left]
                swapped = True


if __name__ == "__main__":
    run_sort(comb_sort)
