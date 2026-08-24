print("===== КАЛЬКУЛЯТОР С ВЫБОРОМ =====")

a = float(input("Введи первое число: ")) # float - чтобы можно было вводить 2.5
b = float(input("Введи второе число: "))
operator = input("Введи знак (+, -, *, /,): ")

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

print("Результат", result)
