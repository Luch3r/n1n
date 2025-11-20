import random

secret_number = random.randint(1, 100)
attempts = 0
guessed = False

print("Я загадал число от 1 до 100. Попробуй угадать!")

while not guessed:
    try:
        guess = int(input("Твоя догадка: "))
        attempts += 1
        
        if guess < secret_number:
            print("Больше!")
        elif guess > secret_number:
            print("Меньше!")
        else:
            guessed = True
            print(f"Поздравляю! Ты угадал число за {attempts} попыток.")
    except ValueError:
        print("Пожалуйста, введите целое число.")