number = int(input("Введите четырех значное число: "))
number1 = 0
number2 = 0
number3 = 0
number4 = 0
number_product = 0


number1 = number // 1000  # 4766 / 1000 = 4
number2 = (number // 100) % 10  # 4766 / 100= 47 % 10 = 7
number3 = (number % 100) // 10
number4 = number % 10

number_product = number1 * number2 * number3 * number4

# print(number1,number2,number3,number4)

print(f"Произведение = {number_product}")
