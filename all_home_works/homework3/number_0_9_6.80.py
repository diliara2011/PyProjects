n = int(input("Введите число: "))
num_0 = 0
num_9 = 0


while n > 0:

    digit = n % 10

    if digit == 0:
        num_0 += 1

    if digit == 9:
        num_9 += 1

    n //= 10

if num_0 < num_9:
    print(f"Кол-во 9 больше чем 0. {"\n"} Кол-во 9 = {num_9} Кол-во 0 = {num_0}")
elif num_0 > num_9:
    print(f"0 больше чем 9. {"\n"} Кол-во 9 = {num_9} Кол-во 0 = {num_0}")
else:
    print(f"0 и 9 одинаковое количество. {"\n"} Кол-во 9 = {num_9} Кол-во 0 = {num_0}")
