students = [
    ("Ali", "Matematika", "Ingliz tili", "Fizika"),
    ("Madina", "Fizika", "Kimyo", "Matematika"),
    ("Aziz", "Tarix", "Matematika", "Kimyo")
]
fanlar=set()
for i in students:
    for j in i[1:]:
        fanlar.add(j)

print(fanlar)