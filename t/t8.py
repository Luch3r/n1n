max_number = None
min_number = None

print("Вводите числа. Для завершения введите 0.")

while True:
    try:
        number = float(input("Введите число: "))
        
        if number == 0:
            break
        
        if number < 0:
            print("Отрицательное число игнорируется")
            continue
        
        if max_number is None or number > max_number:
            max_number = number
        
        if min_number is None or number < min_number:
            min_number = number
            
    except ValueError:
        print("Пожалуйста, введите число!")

if max_number is not None and min_number is not None:
    print(f"Максимальное положительное число: {max_number}")
    print(f"Минимальное положительное число: {min_number}")
else:
    print("Не было введено положительных чисел.")