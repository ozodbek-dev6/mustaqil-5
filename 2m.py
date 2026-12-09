#Do‘konda mavjud bo‘lgan mahsulotlarning nomi va narxlari bor. Foydalanuvchi
#  mahsulot nomini kiritganda, uning narxi chiqarilsin.

products = {"olma": 15000, "banan": 18000, "uzum": 22000}

search_product = input("Mahsulot nomini kiriting: ")

if search_product in products:
    print(f"{search_product.capitalize()} narxi: {products[search_product]} so'm")
else:
    print("Bunday mahsulot mavjud emas")