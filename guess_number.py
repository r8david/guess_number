import random

secret_number = random.randint(1, 100)

print("Угадай число от 1 до 100!")

while True:
    try:
        guess = int(input("Твой вариант: "))
    except ValueError:
        print("Введите целое число.")
        continue

    if guess < secret_number:
        print("Загаданное число больше.")
    elif guess > secret_number:
        print("Загаданное число меньше.")
    else:
        print("Поздравляю! Ты угадал число!")
        break
