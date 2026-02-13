import os
from dataclasses import dataclass

@dataclass
class game():
    id: int
    name:str
    genre: str 
    platform: str
    age: int
    price: int
    rating: float
    status: str
    copy: int


def correct_input(min_number, max_number,massage):
    is_correct_input = False

    while is_correct_input == False:
        try:
            number = int(input(massage))

            if number < min_number or number > max_number:
                print(
                    f"ошибка ввода. число должно быть в границах от {min_number} до {max_number}"
                )
                is_correct_input = False
            else:
                is_correct_input = True
        except:
            print(f"ошибка ввода. вы ввели не число")
            is_correct_input = False

    return number


def input_games():

    admin_answer = "yes"
    games = []

    while admin_answer == "yes":
        
        print("Введите данные фильма")
        name = str(correct_input(1,20,"Название: "))
        genre = str(correct_input(1,15,"Жанр: "))
        platform = str(correct_input(0,10,"Платформа: "))
        age = int(correct_input(0,9999999999999,"Ограничение по возрасту: "))
        price = int(correct_input(0,99999999999999,"Цена: "))
        rating = float(correct_input(0,10,"Рейтинг: "))
        status = str(correct_input(0,10,"Статус: "))
        copy = int(correct_input(0,99999999999999,"Кол-во копий: "))

        games.append(game(0, name, genre, platform,age, price, rating, status, copy ))

        os.system('cls')
        admin_answer = (input("Хотите добавить еще фильм?(yes/no)"))

    return games


#1. поиск игр по части названия (подстрока)
def find_game_name(games):
    user_find = input("Поиск: ")

    for game in games:
        pass





