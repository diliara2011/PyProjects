n = str(input("Введите число: "))

first_num_in_n = 0
first_num = n[0]

for i in n:

    if i == first_num:
        first_num_in_n += 1

print(f"Кол-во первой цифры = {first_num_in_n}")


