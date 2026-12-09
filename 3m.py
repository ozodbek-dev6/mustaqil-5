#Foydalanuvchi do‘stlarining ismlari va ularning telefon raqamlarini lug‘atga kiritib,
#so‘ngra qidiruv orqali raqam topishi kerak.

contacts = {"Ali": "+998901234567", "Vali": "+998911112233"}

search_name = input("Ism kiriting: ")

if search_name in contacts:
    print(f"{search_name} telefon raqami: {contacts[search_name]}")
else:
    print("Bunday kontakt yoq")