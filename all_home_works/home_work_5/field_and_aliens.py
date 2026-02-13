r1 = int(input("Введите r поля фермера Джона: "))
r2 = int(input("Введите r первого круга: "))
r3 = int(input("Введите r второго круга: "))

circle1 = 3.14 * (r1**2)
circle2 = 3.14 * (r2**2)
circle3 = 3.14 * (r3**2)

if circle1 >= circle2 + circle3:
    print("YES")
else:
    print("NO")
