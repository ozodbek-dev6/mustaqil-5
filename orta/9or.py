students = {"Ali": 85, "Vali": 90, "Hasan": 78, "Husan": 88, "Anvar": 92, "Madina": 95}

top_students = sorted(students.items(), key=lambda x: x[1], reverse=True)

print("Top 3 talaba:")

for i in range(3):
    print(f"{i+1}. {top_students[i][0]} - {top_students[i][1]}")