symbol_as_str = input("Введите символ: ")
symbol = symbol_as_str[0]

# print(ord(symbol))

if symbol >= 'a' and symbol <= 'z' or symbol >= 'A' and symbol <= 'Z':
    print("Это английская буква")

    if symbol >= 'a' and symbol <= 'z':
        print("Малнькая")
    else:
        print("Большая")
elif symbol >= '0' and symbol <= '9':
    print("Это цифра")
else:
    print("Это неизвестный символ")