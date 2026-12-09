products = {"olma": 15000, "banan": 18000, "uzum": 22000, "nok": 17000}
cart = {"olma": 2, "banan": 1, "nok": 3}

total = 0

for mahsulot in cart:
    total += products[mahsulot] * cart[mahsulot]

print(f"Umumiy narx: {total} so'm")