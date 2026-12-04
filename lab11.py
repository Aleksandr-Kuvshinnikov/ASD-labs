from sort_io import run_sort


def quick_sort(values):
    pending = [(0, len(values) - 1)]
    while pending:
        first, last = pending.pop()
        while first < last:
            pivot = values[(first + last) // 2]
            lower = first
            index = first
            upper = last
            while index <= upper:
                if values[index] < pivot:
                    values[lower], values[index] = values[index], values[lower]
                    lower += 1
                    index += 1
                elif values[index] > pivot:
                    values[index], values[upper] = values[upper], values[index]
                    upper -= 1
                else:
                    index += 1
            if lower - first < last - upper:
                pending.append((upper + 1, last))
                last = lower - 1
            else:
                pending.append((first, lower - 1))
                first = upper + 1


if __name__ == "__main__":
    run_sort(quick_sort)
