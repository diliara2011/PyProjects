import random

market1 = []
market2 = []
market3 = []

income_market1 = 0
income_market2 = 0
income_market3 = 0


for i in range(10):
    market1.append(random.randint(10_000, 100_000))
for i in range(10):
    market2.append(random.randint(10_000, 100_000))
for i in range(10):
    market3.append(random.randint(10_000, 100_000))


for i in market1:
    income_market1 += i
for i in market2:
    income_market2 += i
for i in market3:
    income_market3 += i


max_income = income_market1

if income_market1 < income_market2:
    max_income = income_market2
if income_market2 < income_market3:
    max_income = income_market3


if max_income == income_market1:
    print(f"Максимальный общий доход за 10 дней получил 1 магазин. Доход = {income_market1}")
elif max_income == income_market2:
    print(f"Максимальный общий доход за 10 дней получил 2 магазин. Доход = {income_market2}")
elif max_income == income_market3:
    print(f"Максимальный общий доход за 10 дней получил 3 магазин. Доход = {income_market3}")


for i in range(10):
    if (market1[i] + market2[i] + market3[i]) < (market1[int(i)+1] + market2[int(i)+1] + market3[int(i)+1]):
        max_income_day = i+1