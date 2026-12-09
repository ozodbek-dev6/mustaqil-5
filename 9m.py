#Dasturlash kurslari va ularning narxlari saqlanadi.
#Foydalanuvchi kurs nomini kiritganda, uning narxi chiqariladi


courses = {"Python": 250000, "C++": 300000, "Java": 280000}

search_course = input("Kurs nomini kiriting: ")

if search_course in courses:
    print(f"{search_course} kursi narxi: {courses[search_course]} so'm")
else:
    print("Bunday kurs bizda mavjud emas")