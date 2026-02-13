berry = input()
berry_list = berry.split()

misha_berry = int(berry_list[0])
masha_berry = int(berry_list[1])
eat_berry = int(berry_list[2])


if misha_berry + masha_berry > eat_berry or misha_berry + masha_berry == eat_berry :
    print(masha_berry+misha_berry-eat_berry)
else:
    print("Impossible")





