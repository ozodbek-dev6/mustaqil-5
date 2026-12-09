movies = {"Titanic": 195, "Avatar": 162, "Interstellar": 169, "The Irishman": 209}

max_vaqt = max(movies.values())

for kino in movies:
    if movies[kino] == max_vaqt:
        print(f"Eng uzoq davom etgan kino: {kino} ({max_vaqt} daqiqa)")