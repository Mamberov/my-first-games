print("===== БЕСКОНЕЧНЫЙ КАЛЬКУЛЯТОР =====")
print("Чтобы выйти, введите 'exit' вместо знака операции")

while True:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    operator = input("Введите знак (+, -, *. /) или 'exit' для выхода: ")

    if operator == 'exit':
        print("Пока! Возвращайся ещё!")
        break

    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        if b == 0:
            result = "Ошибка! На ноль делить нельзя!"
        else:
            result = a / b
    else:
        result = "Я не знаю такого знака!"

    print("Результат:", result)
    print("---")