print("Калькулятор. Для выхода введите 'стоп'")

while True:
    num1_input = input("Введите первое число (или 'стоп' для выхода): ")
    if num1_input.lower() == "стоп":
        break
    
    num2_input = input("Введите второе число (или 'стоп' для выхода): ")
    if num2_input.lower() == "стоп":
        break
    
    operator = input("Введите оператор (+, -, *, /): ")
    if operator.lower() == "стоп":
        break
    
    try:
        num1 = float(num1_input)
        num2 = float(num2_input)
        
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                print("Ошибка: деление на ноль!")
                continue
        else:
            print("Неизвестный оператор!")
            continue
        
        print(f"Результат: {num1} {operator} {num2} = {result}")
        
    except ValueError:
        print("Ошибка: введите корректные числа!")