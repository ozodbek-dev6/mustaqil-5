students = {"Ali": 7, "Vali": 5, "Hasan": 12, "Madina": 9, "Husan": 6}

max_kitob = max(students.values())

for ism in students:
    if students[ism] == max_kitob:
        print(f"Eng ko'p kitob o'qigan: {ism} ({max_kitob} ta kitob)")