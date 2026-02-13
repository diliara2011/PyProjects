import os
import random

SYMBOL_FOR_1 = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 0], ["+", "-"]]
SYMBOL_FOR_2 = [[], ["+", "-", "*", "/"]]
SYMBOL_FOR_3 = [[], ["+", "-", "*", "/"]]

HP_BOSS = 100
HP_USER = 100

STAGE_LOBBY = 1
STAGE_ROOM1 = 2
STAGE_ROOM2 = 3
STAGE_ROOM3 = 4

global_current_stage = STAGE_LOBBY

is_win = False


def fill_difficulty(SYMBOL_FOR):
    if SYMBOL_FOR == SYMBOL_FOR_2:
        for i in range(1, 50):
            SYMBOL_FOR_2[0].append(i)
    if SYMBOL_FOR == SYMBOL_FOR_3:
        for i in range(1, 100):
            SYMBOL_FOR_3[0].append(i)


def welcome_print():
    print()
    print(
        "Добро пожаловать в математическую игру с битвой против боссов! \
          \n------------------------------------------------------\n"
        "Тебе предстоит наносить урон с помощью верно решенных примеров."
    )
    input("Нажмите Enter")


def what_current_symbol():
    print("Выбери уровень сложности \n1/2/3")
    difficulty_level = int(input("Ответ: "))
    print("Вот вот начнется игра!")
    input("Нажмите Enter")
    os.system('cls')
    current_symbol = 0
    if difficulty_level == 1:
        current_symbol = SYMBOL_FOR_1
    if difficulty_level == 2:
        current_symbol = SYMBOL_FOR_2
    if difficulty_level == 3:
        current_symbol = SYMBOL_FOR_3

    return current_symbol


fill_difficulty(SYMBOL_FOR_2)
fill_difficulty(SYMBOL_FOR_3)


def fight_with_boss(symbol_for, HP_BOSS,HP_USER):
    correct_answers = 0
    while is_win == False:
        example_create = [
            random.choice(symbol_for[0]),
            random.choice(symbol_for[1]),
            random.choice(symbol_for[0]),
        ]
        example = ""

        for i in range(3):
            example += str(example_create[i])

        print("------------------------------------------------------")
        print("хп противника: ", HP_BOSS)
        print("хп игрока: ", HP_USER)
        print("------------------------------------------------------")
        print(example)
        user_answer = float(input("Ответ: "))

        if user_answer == eval(example):
            correct_answers += 1
            
            if correct_answers == 5:
                print("Класс! Правильный ответ!")
                print("Уже пять правильных ответов!! \nС этого момента -25 ХП противника ")
                HP_BOSS -= 25
                input("Нажмите Enter")

            if correct_answers > 5:
                print("Класс! Правильный ответ! \nХП противника - 25")
                HP_BOSS -= 25
                input("Нажмите Enter")

            
            if correct_answers < 5:
                print("Класс! Правильный ответ! \nХП противника - 10")
                HP_BOSS -= 10
                input("Нажмите Enter")


            os.system('cls')



            if HP_BOSS <= 0:
                print("Вы победили противника!")
                print("Сейчас вы пойдете к следующему")
                is_win == True
                input("Нажмите Enter")

        elif user_answer != eval(example):
            print("О нет! Ты решил неправильно! \nЗа это тебе -10 ХП")
            HP_USER -= 10
            input("Нажмите Enter")

        print("*************************************************")
        os.system('cls')


welcome_print()

current_symbol = what_current_symbol()

print("*************************************************")
print("Здраствуй игрок! Решай примеры чтобы победить, но только праивльно \nИначе урон будет наноситься тебе!!")
fight_with_boss(current_symbol, 100,100)

print("*************************************************")
print("Добро пожаловать к противнику номер 2 \nГотовься теперь у него 150 ХП!! \nИ за неправильные ответы тебе будет наноситься урон!")
input("Нажмите Enter")
fight_with_boss(current_symbol, 150,100)
fight_with_boss(current_symbol, 200,100)
fight_with_boss(current_symbol, 300,100)
