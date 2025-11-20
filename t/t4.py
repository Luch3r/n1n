initial_deposit = float(input("Введите начальную сумму вклада: "))
interest_rate = float(input("Введите годовую процентную ставку (%): "))
target_amount = float(input("Введите желаемую конечную сумму: "))

current_amount = initial_deposit
years = 0

while current_amount < target_amount:
    years += 1
    current_amount += current_amount * (interest_rate / 100)
    print(f"Год {years}: {current_amount:.2f} руб.")

print(f"Потребуется {years} лет чтобы достичь суммы {current_amount:.2f} руб.")