from sort_io import run_sort

"""
values = [5, 3, 1, 4]
index = 1 
value = values[index] # 3
position = index # 1
5 > 3
values[position] = values[position - 1] # values[1] = 5
position = 0

values[0] = 3

"""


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
