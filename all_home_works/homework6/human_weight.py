import random

human_weight = []

for _ in range(10):
    random_weight = random.randint(40,100)
    human_weight.append(random_weight)

print(human_weight)

max_weight = max(human_weight)
min_weight = min(human_weight)

print(min_weight)
print(max_weight)

if max_weight/min_weight > 2:
    print(True)
else:
    print(False)