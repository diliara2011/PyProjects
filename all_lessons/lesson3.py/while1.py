import math

number = 0

while number <= 0:
    number = float(input("Введите число для извлечения квадоатного корня"))

    if number <= 0:
        print(f"Ошибка. Вы ввели число <= 0")

result = math.sqrt(number)

print(f"квадратный корень из числа {number} = {result}")
