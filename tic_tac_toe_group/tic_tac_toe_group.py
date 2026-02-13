import random

is_running_game = True

while is_running_game:

    ZERO = "0"
    CROSS = "x"
    EMPTY_CELL = "."
    user_choice = 0
    comp_choice = 0
    field = []

    COLS = 3
    ROWS = 3

    is_winn = ""
        
    print("Добро пожаловать в игру крестики-нолики!")

    user_choice = input("Введите каким символом будете играть х или 0: ")
    user_choice.lower()

    while True:
            
        if user_choice == ZERO:
            comp_choice = CROSS
            break
        elif user_choice == CROSS:
            comp_choice = ZERO
            break
        else:
            user_choice = input("Неверный символ. Введите еще раз: ")

    print(f"Ваш выбор - {user_choice}. Приятной игры!")

    User_step = "USER"
    Comp_step = "COMP"
    current_step = ""

    steps = 0

    FILLED_CELL_USER = user_choice
    FILLED_CELL_COMP = comp_choice

    for i in range(ROWS):
        field.append([])
        for j in range(COLS):
            field[i].append(EMPTY_CELL)

    for i in range(ROWS):
        for j in range(COLS):
            print(field[i][j], end=" ")
        print()

        
    if random.randint(1, 10) < 5:
        current_step = User_step
    else:
        current_step = Comp_step

    game_is_running = True

    while game_is_running == True:

        

        if current_step == User_step:
            print("Ход человека:")
            i_input = int(input("введите номер строки: ")) -1
            j_input = int(input("введите номер столбца: ")) -1

            while True:
                if i_input > ROWS-1 or i_input < 0:
                    print("Вы ввели не существующую строчку!")
                    print("Номерация идет от 1 до 3")
                    i_input = int(input("Введите номер строчки: ")) - 1
                else:
                    break
                    
            while True:
                if j_input > ROWS-1 or j_input < 0:
                    print("Вы ввели не существующий столбец!")
                    print("Номерация идет от 1 до 3")
                    j_input = int(input("Введите номер столбца: ")) - 1
                else:
                    break

            while field [i_input][j_input] != EMPTY_CELL:
                print("Вы можете поставить ТОЛЬКО в пустую ячейку!")

                i_input = int(input("введите номер строки: ")) -1
                j_input = int(input("введите номер столбца: ")) -1

            field[i_input][j_input] = FILLED_CELL_USER
            steps +=1

            for i in range(ROWS):
                for j in range(COLS):
                    print(field[i][j], end=" ")  # Вывод поля
                print()
            print()

            current_step = Comp_step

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

            if steps == 9:
                    print("Победил никто!")
                    is_winn = "nobody"


        elif current_step == Comp_step:
            print("Ход компьютера (нажмите Enter):")
            input()

            i_input = random.randint(0, ROWS -1)
            j_input = random.randint(0, COLS -1)
    
            while field[i_input][j_input] != EMPTY_CELL:
                i_input = random.randint(0, ROWS -1)
                j_input = random.randint(0, COLS -1)

            field[i_input][j_input] = FILLED_CELL_COMP
            steps += 1

            for i in range(ROWS):
                for j in range(COLS):
                    print(field[i][j], end=" ")  # Вывод поля
                print()
            print()

            current_step = User_step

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

            game_is_running = False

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

            game_is_running = False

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

            game_is_running = False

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
            
        