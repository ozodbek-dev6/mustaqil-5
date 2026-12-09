stock = {"olma": 10, "banan": 0, "uzum": 5, "nok": 0, "shaftoli": 3}

tugagan = []

for mahsulot in stock:
    if stock[mahsulot] == 0:
        tugagan.append(mahsulot)

print(f"Tugagan mahsulotlar: {', '.join(tugagan)}")