while True:
    user_input = input("Введите положительное целое число: ")
    
    if user_input.isdigit():
        number = int(user_input)
        if number > 0:
            print(f"Спасибо! Вы ввели: {number}")
            break
        else:
            print("Число должно быть положительным!")
    else:
        print("Это не положительное целое число!")