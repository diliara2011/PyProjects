import random

is_running_game = True

while is_running_game:

    user_choice = -1
    comp_choice = -1


    CROSS = "X"
    ZERO = "0"
    EMPTY_SPASE = "."

    COLS = 3
    ROWS = 3

    is_winn = ""

    if user_choice == -1:
        print("Добро пожаловать в игру! Выберите символ которым будете играть!")
        user_choice = input("X/0: ")
        user_choice.upper()

    while True:

        if user_choice == CROSS:
            print("Вы играете за крестик")
            comp_choice = ZERO
            break
        elif user_choice == ZERO:
            print("Вы играете за нолик")
            comp_choice = CROSS  # Проверка на Х/0
            break
        else:
            print("Вы ввели не тот символ. Введите заново:")
            user_choice = input("X/0: ")



    field = []

    for i in range(ROWS):
        field.append([])  # Создание поля
        for j in range(COLS):
            field[i].append(EMPTY_SPASE)

    print("Нажмите Enter чтобы начать!")
    input()

    for i in range(ROWS):
        for j in range(COLS):
            print(field[i][j], end=" ")  # Вывод поля
        print()
    print()

    now_step = random.randint(1, 2)

    game_steps_run = True

    steps = 0

    while game_steps_run:

        if now_step == 1:
            print("Ходит игрок!")
            i_user = int(input("Введите номер строчки: ")) - 1
            j_user = int(input("Введите номер столбца: ")) - 1  # Ход игрока

            while True:

                if i_user > ROWS-1 or i_user < 0:
                    print("Вы ввели не существующую строчку", "Нумерация идет от 1 до 3")
                    i_user = int(input("Введите номер строчки: ")) - 1
                
                else:
                    break
                

            while True:

                if j_user > ROWS-1:
                    print("Вы ввели не существующий столбец!")
                    print("Номерация идет от 1 до 3")
                    j_user = int(input("Введите номер столбца: ")) - 1
                elif j_user < 0:
                    print("Вы ввели не существующий столбец!")
                    print("Номерация идет от 1 до 3")
                    j_user = int(input("Введите номер столбца: ")) - 1
                else:
                    break



            while True:

                if field[i_user][j_user] == ".":
                    field[i_user][j_user] = user_choice     # Проверка на пустую клетку
                    steps+= 1                                
                    break
                else:
                    print("На этом месте уже есть символ! Введите заново: ")
                    j_user = int(input("Введите номер столбца: ")) - 1
                    i_user = int(input("Введите номер строчки: ")) - 1

            for i in range(ROWS):
                for j in range(COLS):
                    print(field[i][j], end=" ")  # Вывод поля
                print()
            print()

            now_step = 2

            if field[0][0] == user_choice and field[1][0] == user_choice and field[2][0] == user_choice:
                is_winn = "user"
            elif field[0][1] == user_choice and field[1][1] == user_choice and field[2][1] == user_choice:
                is_winn = "user"
            elif field[0][2] == user_choice and field[1][2] == user_choice and field[2][2] == user_choice:
                is_winn = "user"

            elif field[0][0] == user_choice and field[0][1] == user_choice and field[0][2] == user_choice:
                is_winn = "user"
            elif field[1][0] == user_choice and field[1][1] == user_choice and field[1][2] == user_choice:
                is_winn = "user"
            elif field[2][0] == user_choice and field[2][1] == user_choice and field[2][2] == user_choice:
                is_winn = "user"

            elif field[0][0] == user_choice and field[1][1] == user_choice and field[2][2] == user_choice:
                is_winn = "user"
            elif field[2][0] == user_choice and field[1][1] == user_choice and field[0][2] == user_choice:
                is_winn = "user"

        else:
            print("Ходит компьютер! (Нажмите Enter)")
            input()
            j_comp = random.randint(0, COLS - 1)
            i_comp = random.randint(0, ROWS - 1)  # Ход компа

            while True:

                if field[i_comp][j_comp] == ".":
                    field[i_comp][j_comp] = comp_choice
                    steps += 1
                    break
                else:
                    j_comp = random.randint(0, COLS - 1)
                    i_comp = random.randint(0, ROWS - 1)

            for i in range(ROWS):
                for j in range(COLS):
                    print(field[i][j], end=" ")  # Вывод поля
                print()
            print()

            now_step = 1

            if field[0][0] == comp_choice and field[1][0] == comp_choice and field[2][0] == comp_choice:
                is_winn = "comp"
            elif field[0][1] == comp_choice and field[1][1] == comp_choice and field[2][1] == comp_choice:
                is_winn = "comp"
            elif field[0][2] == comp_choice and field[1][2] == comp_choice and field[2][2] == comp_choice:
                is_winn = "comp"

            elif field[0][0] == comp_choice and field[0][1] == comp_choice and field[0][2] == comp_choice:
                is_winn = "comp"
            elif field[1][0] == comp_choice and field[1][1] == comp_choice and field[1][2] == comp_choice:
                is_winn = "comp"
            elif field[2][0] == comp_choice and field[2][1] == comp_choice and field[2][2] == comp_choice:
                is_winn = "comp"

            elif field[0][0] == comp_choice and field[1][1] == comp_choice and field[2][2] == comp_choice:
                is_winn = "comp"
            elif field[2][0] == comp_choice and field[1][1] == comp_choice and field[0][2] == comp_choice:
                is_winn = "comp"

            if steps == 9:
                print("Победил никто!")
                is_winn = "nobody"
                

        if is_winn == "comp":

            print("Выиграл компьютер!")

            game_steps_run = False

            print("Хотите поиграть еще раз?")
            play_again = input("Да/Нет: ")
            play_again.lower()

            while True:

                if play_again == "да":
                    is_running_game = True
                    field = []
                    break
                elif play_again == "нет":
                    is_running_game = False
                    print("До встречи в новой игре!")
                    break
                else:
                    print("Напишите да или нет:")
                    play_again = input("Да/Нет: ")

        elif is_winn == "user":

            print("Выиграл игрок!")

            game_steps_run = False

            print("Хотите поиграть еще раз?")
            play_again = input("Да/Нет: ")
            play_again.lower()

            while True:

                if play_again == "да":
                    is_running_game = True
                    field = []
                    break
                elif play_again == "нет":
                    is_running_game = False
                    print("До встречи в новой игре!")
                    break
                else:
                    print("Напишите да или нет:")
                    play_again = input("Да/Нет: ")

        elif is_winn == "nobody":

            game_steps_run = False

            print("Хотите поиграть еще раз?")
            play_again = input("Да/Нет: ")
            play_again.lower()

            while True:

                if play_again == "да":
                    is_running_game = True
                    field = []
                    break
                elif play_again == "нет":
                    is_running_game = False
                    print("До встречи в новой игре!")
                    break
                else:
                    print("Напишите да или нет:")
                    play_again = input("Да/Нет: ")

            
