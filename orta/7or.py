grades = {
    "Ali": {"Matematika": 85, "Fizika": 90, "Ingliz tili": 78},
    "Vali": {"Matematika": 88, "Fizika": 85, "Ingliz tili": 82},
    "Hasan": {"Matematika": 92, "Fizika": 80, "Ingliz tili": 85}
}

grades_max = {"Matematika": 0, "Fizika": 0, "Ingliz tili": 0}

for ism in grades:
    for fan in grades_max:
        if grades[ism][fan] > grades_max[fan]:
            grades_max[fan] = grades[ism][fan]

for ism in grades:
    for fan in grades_max:
        if grades_max[fan] == grades[ism][fan]:
            print(f"{fan} bo'yicha eng yuqori ball: {ism} ({grades_max[fan]})")