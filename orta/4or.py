salaries = {"Dasturchi": 7000000, "Menejer": 8500000, "HR": 6000000}

for lavozim in salaries:
    bonus = salaries[lavozim] * 10 / 100
    print(f"{lavozim} bonusi: {int(bonus)} so'm")