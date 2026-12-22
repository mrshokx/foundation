import json

with open("students.json", encoding="utf-8") as f:
    items=json.load(f)

for item in items:
    print(item)

print("\nPython oqidigan talabalar: \n")
for item in items:
    if "Python" in item["courses"]:    
        print(item["name"])

kurslar={}
for item in items:
    for kurs in item["courses"]:
        if kurs in kurslar:
            kurslar[kurs]+=1
        else:
            kurslar[kurs]=1

print("\nKurslar boyicha talabalar soni: ")
for kurs in kurslar:
    print(kurs, ":", kurslar[kurs], "ta")