import random

num = random.randint(100, 999)
print(num)

first_num = (num // 100)
new_num = (num % 100) * 10 + first_num

print(f"new num: {new_num}")
