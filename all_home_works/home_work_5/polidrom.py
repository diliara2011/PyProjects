polidron = int(input("Введите число: "))
polidron1 = polidron
polidron_verce = 0

while 1000 >= polidron or polidron >= 9999:
    polidron = int(input("Введите число: "))

while polidron1 > 0:
    polidron_last_num = polidron1 % 10
    polidron1 //= 10
    polidron_verce = polidron_verce * 10 + polidron_last_num

if polidron == polidron_verce:
    print("YES")
elif polidron != polidron_verce:
    print("NO")
