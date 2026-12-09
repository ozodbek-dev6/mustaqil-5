#Kutubxonadagi kitoblarning nomi va ularning mualliflari saqlanadi.
#Foydalanuvchi kitob nomini kiritganda, muallif ismi chiqariladi.

books = {"Harry Potter": "J.K. Rowling", "1984": "George Orwell", "Dunyo ishlari": "O'tkir Hoshimov"}

search_book = input("Kitob nomini kiriting: ")

if search_book in books:
    print(f"{search_book} muallifi: {books[search_book]}")
else:
    print("Bunday kitob kiritilmagan")