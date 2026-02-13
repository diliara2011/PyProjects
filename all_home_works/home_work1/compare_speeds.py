speed_kilometer = int(input("Скорость в км/ч: "))
speed_meter = int(input("Скорость в м/c: "))

speed_kilometer = speed_kilometer / 3.6

# print(f"Скорость из км/ч в м/с: {speed_kilometer}")

if speed_kilometer > speed_meter:
    print("Скорость в км/ч больше")
elif speed_kilometer < speed_meter:
    print("Скорость в м/с больше")
else:
    print("Скорости равны")
