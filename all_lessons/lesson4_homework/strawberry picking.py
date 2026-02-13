masha_strawberry = int(input("Сколько ягод собрала Маша: "))
misha_strawberry = int(input("Сколько ягод собрала Миша: "))
eat_strawberry = int(input("Сколько  ягод съели они вместе: "))
picked_berries = masha_strawberry + misha_strawberry


if picked_berries == eat_strawberry or picked_berries > eat_strawberry:
    print(picked_berries)
else:
    print("Impossible")