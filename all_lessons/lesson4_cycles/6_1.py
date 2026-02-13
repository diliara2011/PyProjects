current_number = -1
sum_number = 0
cout_numbers = 0
is_run = True

while is_run == True:
    current_number = int(input("Введите очерендное число: "))

    if current_number != 999:
        sum_number += current_number
        cout_numbers += 1
    else:
        answer = input("Вы хотите добавить это число к числовому ряду(y/n)?")
        if answer == "y":
            sum_number += current_number
            cout_numbers += 1
        else:
            is_run = False

print(f"Сумма всех чисел: {sum_number}")
print(f"Всего введено чисел: {cout_numbers}")
