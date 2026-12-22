students = {"Ali": 7, "Vali": 5, "Hasan": 12, "Madina": 9, "Husan": 6}

kop=(max(students, key=students.get))
print(f"Eng ko'p kitob o'qigan: {kop} ({students[kop]} ta kitob)")