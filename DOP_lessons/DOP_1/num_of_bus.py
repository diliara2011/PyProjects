num_bus = input()
num_bus_list = num_bus.split()

correct_letters = ["A","B","C","E","H","K","M","O","P","T","X","Y"]
correct_nums = ["0","1","2","3","4","5","6","7","8","9"]

correct = 0

digit_num_bus = int(num_bus_list[0])

for i in range(1,digit_num_bus-1):
    
    num = num_bus_list[i]

    for item in correct_letters:

        if num[0::] == item:
            correct += 1
        if num[5:5] == item:
            correct += 1
        if num[4:4] == item:
            correct += 1

    for item in correct_nums:

        if num[1:1] == item:
            correct += 1
        if num[2:2] == item:
            correct += 1
        if num[3:3] == item:
            correct += 1


    if correct < 6:
        print("no")
    if correct == 6:
        print("yes")
        
    correct = 0