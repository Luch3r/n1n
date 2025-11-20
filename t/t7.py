previous_number = None
total_sum = 0
count = 0

print("Вводите числа. Цикл прервется при двух одинаковых числах подряд или сумме > 100")

while True:
    try:
        current_number = float(input("Введите число: "))
        count += 1
        total_sum += current_number
        
        if previous_number == current_number:
            print("Обнаружены два одинаковых числа подряд!")
            break
        
        if total_sum > 100:
            print("Сумма чисел превысила 100!")
            break
        
        previous_number = current_number
        
    except ValueError:
        print("Пожалуйста, введите число!")

print(f"Всего введено чисел: {count}")
print(f"Сумма всех чисел: {total_sum}")