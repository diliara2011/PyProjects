circle = float(input("Введите радиус круга: "))
square = float(input("Введите сторону квадрата: "))

circle = 3.14 * circle**2
square = square**2

print(f"S-квадрата = {square} S-круга = {circle}")

if square > circle:
    print("Площадт квадрата больше")

elif square < circle:
    print("Площадь круга бальше")
else:
    print("Площади равны")
