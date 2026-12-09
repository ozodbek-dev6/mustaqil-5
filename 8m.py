#Bir oy davomida har kunlik harorat ma’lumotlari
#saqlanadi. Foydalanuvchi sana kiritganda, shu kundagi harorat chiqadi.

weather = {"1-fevral": -2, "2-fevral": 0, "3-fevral": 3}

search_date = input("Sanani kiriting: ")

if search_date in weather:
    print(f"{search_date} harorati: {weather[search_date]} °C")
else:
    print("Bu sana uchun harorat yozilmagan")