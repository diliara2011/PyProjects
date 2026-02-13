import random

arrow_y = random.randint(0, 360 - 1)
print(arrow_y)


hour = arrow_y // 30
minute = arrow_y * 2

print(f"Прошло {hour} часов")
print(f"Прошло {minute} минут")