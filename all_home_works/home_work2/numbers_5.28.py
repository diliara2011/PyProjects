end_number = 0
number1 = int(input("Введите число: "))
number2 = int(input("Введите  второе число: "))

while number1 <= number2:
    number = number1 + 1
    end_number = number1 * number
    number1 += 1
    print(f"Число {end_number}")

print(f"Произведение = {end_number}")
