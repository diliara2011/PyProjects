money = 100

money_for_bull = 10
money_for_cow = 5
money_for_calf = 0.5

all_animals = 0


while all_animals < 100:

    if money > money_for_calf:
        money -= money_for_calf
        all_animals +=1
        print(f"Money = {money} Animals = {all_animals}")
        

    elif money > money_for_cow:
        money -= money_for_cow
        all_animals +=1
        print(f"Money = {money} Animals = {all_animals}")
        

    else: #money > money_for_bull:
        money -= money_for_bull
        all_animals +=1
        print(f"Money = {money} Animals = {all_animals}")
        


print(f"Money = {money} Animals = {all_animals}")