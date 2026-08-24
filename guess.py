import random

print("===== Угадай число =====")
print("Я загадал число от 1 до 100. Попробуй угадать!")

secret = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Твоё предположение: "))
    attempts += 1

    if guess < secret:
        print("Загаданное число БОЛЬШЕ")
    elif guess > secret:
        print("Загаданное число МЕНЬШЕ")
    else:
        print(f"Поздравляю! Ты угадал за {attempts} попыток!")
        break

