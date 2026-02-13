def input_number(message):
    is_good_number = False
    number = 0 
    while is_good_number == False:
        temp = input(message)

        if temp.isdigit() == True:
            number = int(temp)
            is_good_number = True
        else:
            print("Ошибка. Вы ввели не число")
    number = int(input(message))
    return number
def sum_numbers(a,b):
    return a + b

a = input_number("Введите первое число: ")
b = input_number("Введите второе число: ")

result = sum_numbers(a,b)

print(f"сумма = {result}")
