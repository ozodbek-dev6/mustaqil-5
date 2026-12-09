#Kompaniyada ishlovchi xodimlarning ismlari va ularning lavozimlari saqlanadi. 
#Foydalanuvchi ism kiritganda, lavozimi chiqariladi.

employees = {"Anvar": "Dasturchi", "Madina": "HR", "Rustam": "Menejer"}

search_employee = input("Xodim ismini kiriting: ")

if search_employee in employees:
    print(f"{search_employee} lavozimi: {employees[search_employee]}")
else:
    print("Bunaqa xodm yoq")