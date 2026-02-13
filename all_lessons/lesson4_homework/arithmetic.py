a = int(input("Введите число A: "))
b = int(input("Введите число A: "))
c = int(input("Введите число A: "))

if a and b <= 10**2 and c <= 10**6:
    if a*b == c:
        print("YES")
    elif a*b != c:
        print("NO")
