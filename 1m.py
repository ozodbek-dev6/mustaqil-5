#Talabalarning ismlari va ularning baholarini saqlaydigan lug‘at tuzing.
#  Foydalanuvchi ism kiritganda, uning bahosini chiqaring.



students = {"Ali": 85, "Vali": 90, "Hasan": 78, "Husan": 88}

search_name = input("Ismini kiriting: ")

if search_name in students:
    print(f"{search_name} bahosi: {students[search_name]}")
else:
    print("Bunday talaba topilmadi")