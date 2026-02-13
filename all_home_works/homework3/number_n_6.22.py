n = int(input("Введите число: "))
digit = 0
end_num_n = n % 10


num_3_in_n = 0
end_num_in_n = 0
even_numbers = 0
sum_num_n = 0
product_num_n = 1
quantity_5_0_in_n = 0

while n > 0:
    digit = n % 10
    # print(f"digit = {digit}")

    if digit == 3:  # a
        num_3_in_n += 1

    if digit == end_num_n:  # б
        end_num_in_n += 1

    if digit % 2 == 0:  # в
        even_numbers += 1

    if digit > 5:  # г
        sum_num_n += digit

    if digit > 7:  # д
        product_num_n *= digit

    if digit == 5:  # е
        quantity_5_0_in_n += 1

    if digit == 0:  # е
        quantity_5_0_in_n += 1

    n = n // 10


# for i in str(n):

#     if int(i) == 3:  # a
#         num_3_in_n += 1
#         # print(f"i = {i}")

#     if str(i) == str(n)[-1]:  # б
#         end_num_in_n += 1
#         # print(f"i = {i}")

#     if int(i) % 2 == 0:  # в
#         even_numbers += 1
#         # print(f"i = {i}")

#     if int(i) > 5:  # г
#         sum_num_n += int(i)
#         # print(f"i = {i}")

#     if int(i) > 7:  # д
#         product_num_n *= int(i)
#         # print(f"i = {i}")

#     if int(i) == 5:  # е
#         quantity_5_0_in_n += 1
#         print(f"i = {i}")

#     if int(i) == 0:  # е
#         quantity_5_0_in_n += 1
#         print(f"i = {i}")

print(f"Кол-во цифр 3 = {num_3_in_n}")  # а
print(f"Кол-во последней цифры  = {end_num_in_n}")  # б
print(f"Кол-во четных цифр = {even_numbers}")  # в
print(f"Сумма цифр, больших пяти = {sum_num_n}")  # г
print(f"Произведение цифр, больших семи = {product_num_n}")  # д
print(f"Цифры 0 и 5 (всего) = {quantity_5_0_in_n}")  # е
