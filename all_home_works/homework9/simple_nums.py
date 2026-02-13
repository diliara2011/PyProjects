def simple_num(num):
    simple_num = 0
    
    for j in range(1,num+1):

        if num % j == 0:
            simple_num += 1


    if simple_num == 2:
        return "Число простое"
    else:
        return "Число НЕ простоe"


j = 0
for i in range(100,9999+1):
    def_answer = simple_num(i)
    if def_answer == "Число простое":
        j += 1

print(f"{j} простых чисел")

