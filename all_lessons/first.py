import random

comp_number = random.randint(1, 100)
user_number = 0
is_guess = False

print("Я загадал число от 1 до 100, попробуй отгадать")

while is_guess == False:
    user_number = int(input("Введи свое число: "))

    if user_number > comp_number:
        print("Введите поменьше")
    elif user_number < comp_number:
        print("Введите побольше")
    else:
        print("Урааа вы победили!!")
        is_guess = True
