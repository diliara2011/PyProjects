import random

ZERO = "o"
CROSS = "x"
EMPTY_CELL = "."
user_choice = 0
comp_choice = 0
field = []

COLS = 3
ROWS = 3

for i in range(ROWS):
    field.append([])
    for j in range(COLS):
        field[i].append(EMPTY_CELL)

    
print("Добро пожаловать в игру крестики-нолики!")

while True:
    user_choice = input("Введите каким символом будете играть х или о: ")
    if user_choice == ZERO:
        comp_choice = CROSS
        break
    elif user_choice == CROSS:
        comp_choice = ZERO
        break
    else:
        user_choice = input("Неверный символ. Введите еще раз: ")
        if user_choice == ZERO:
            comp_choice = CROSS
            break
        elif user_choice == CROSS:
            comp_choice = ZERO
            break

print(f"Ваш выбор - {user_choice}. Приятной игры!")

User_step = ""
Comp_step = ""
current_step = ""

if random.randint(1, 10) < 5:
    current_step = User_step
else:
    current_step = Comp_step

game_is_running = True

while game_is_running == True:
    for i in range(ROWS):
        for j in range(COLS):
            print(field[i][j], end="")
        print()

    game_is_running = False