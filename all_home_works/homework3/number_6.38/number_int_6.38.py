n = int(input("Введите число: "))

first_num_in_n = 0
first_num = n
digit = 0

while n > 0:

    while first_num >= 10:
        first_num //= 10

    digit = n % 10

    # print(f"digit = {digit}")

    if digit == first_num:
        first_num_in_n += 1

    n = n // 10

print(f"Кол-во первой цифры = {first_num_in_n}")

