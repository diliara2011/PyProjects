import random

evaluations = []

fives_and_fours = 0

for _ in range(10):
    random_num = random.randint(2,5)
    evaluations.append(random_num)
print(evaluations)

for i in evaluations:
    if i == 4:
        fives_and_fours +=1
    if i == 5:
        fives_and_fours +=1

print(f"Кол-во 4 и 5 = {fives_and_fours}")