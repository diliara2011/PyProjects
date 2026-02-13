i = 0
n = 100
sum_dist = 0
dist_from_home = 0


while i < n:
    i +=1
    sum_dist = sum_dist + 1 / i 
    if 1% 2 !=0:
        dist_from_home = dist_from_home + 1 /i
    else:
        dist_from_home = dist_from_home - 1 /i

print(f"Суммарная дистанция {sum_dist:.2f} км")
print(f"дистанция от дома {dist_from_home:.2f} км")