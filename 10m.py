#Mashhur futbol jamoalarining nomi va ularning FIFA reytingi saqlanadi.
# Foydalanuvchi jamoa nomini kiritganda, reyting chiqariladi.

teams = {"Brazil": 1, "Argentina": 2, "France": 3}

search_team = input("Jamoa nomini kiritin: ")

if search_team in teams:
    print(f"{search_team} FIFA reytingi: {teams[search_team]}")
else:
    print("Bunday jamoa reytingsa kiritilmagan")