nuts = input()
nuts_list = nuts.split()

cones = int(nuts_list[0])
nut_in_cones = int(nuts_list[1])
nuts_for_winter = int(nuts_list[2])

if cones*nut_in_cones < nuts_for_winter:
    print("NO")
else:
    print("YES")