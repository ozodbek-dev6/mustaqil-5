resignations = [2020, 2021, 2020, 2019, 2021, 2021, 2020, 2019, 2020, 2021, 2019]

years = {}

for yil in resignations:
    if yil in years:
        years[yil] += 1
    else:
        years[yil] = 1

max_son = max(years.values())

for yil in years:
    if years[yil] == max_son:
        print(f"Eng ko'p xodim ketgan yil: {yil} ({max_son} ta)")