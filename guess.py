import random

RECORDS_FILE = "records.txt"

def load_record():
    """Загружает рекорд из файла, если файла нет - возвращает None"""
    try:
        with open(RECORDS_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return None
def save_record(record):
    """Сохраняет рекорд в файл"""
    with open(RECORDS_FILE, "w") as f:
        f.write(str(record))

print("===== УГАДАЙ ЧИСЛО =====")

record = load_record()
if record is not None:
    print(f"🏆 Текущий рекорд: {record} попыток!")
else:
    print(f"🎯 Рекордов пока нет. Установи свой первый!")

secret = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Твоё предположение: "))
    attempts += 1

    if guess < secret:
        print("Загаданное число БОЛЬШЕ")
    if guess > secret:
        print("Загаданное число МЕНЬШЕ")

    else:
        print(f"🎉 Поздравляю! Ты угадал за {attempts} попыток!")

        # Проверяем рекорд
        if record is None or attempts < record :
            print (f"🔥 НОВЫЙ РЕКОРД! ({attempts} попыток)")
            save_record(attempts)
        else:
            print(f"Рекорд остаётся: {record} попыток.")

        break