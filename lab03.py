def products_up_to(limit):
    products = []
    power_of_three = 1
    while power_of_three <= limit:
        product_with_five = power_of_three
        while product_with_five <= limit:
            product = product_with_five
            while product <= limit:
                products.append(product)
                product *= 7
            product_with_five *= 5
        power_of_three *= 3
    return sorted(products)


if __name__ == "__main__":
    try:
        print(*products_up_to(int(input())))
    except ValueError:
        print("Введите целое число")
