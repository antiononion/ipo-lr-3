import math
# Вписываем значения 1 и 2 числа
number1=int(input("Введите первое число для сравнения = "))
number2=int(input("Введите второе число для сравнения = "))
# Создаем условие для их сравнения
if number1>number2:
# Выводим результат
    print(number1,'>',number2)
else:
# Выводим альтернативный результат
    print(number2,'>',number1)