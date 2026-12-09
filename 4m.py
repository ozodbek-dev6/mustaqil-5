#Mashinalarning modellari va ishlab chiqarilgan yili saqlanadi. 
#Foydalanuvchi modelni kiritganda, u yili chiqariladi.
cars = {"Malibu": 2020, "Captiva": 2018, "Nexia": 2015}

search_car = input("Mashina modelini kiriting: ")

if search_car in cars:
    print(f"{search_car} {cars[search_car]}-yilda ishlab chiqarilgan.")
else:
    print("Bunday mashina yo")