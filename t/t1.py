numbers_input = input("Введите числа через пробел: ")
numbers = [float(x) for x in numbers_input.split()]

sum_result = 0
for num in numbers:
    sum_result += num
print(f"Сумма чисел: {sum_result}")

product_result = 1
for num in numbers:
    product_result *= num
print(f"Произведение чисел: {product_result}")