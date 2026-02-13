shots = input()
shots_list = shots.split()

harry_shots = int(shots_list[0])
larry_shots = int(shots_list[1])

banks = harry_shots + larry_shots - 1

print(banks- harry_shots, banks - larry_shots)