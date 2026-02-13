import random

speeds = []

for i in range(1, 40 + 1):
    rabdom_speed = random.randint(150, 350)
    speeds.append(rabdom_speed)

print(speeds, end="\n")

max_speed = max(speeds)
min_speed = min(speeds)

print(f"max_speed = {max_speed}", end="\n")
print(f"min_speed = {min_speed}", end="\n")
