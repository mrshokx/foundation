grades = {
    "Ali": 85,
    "Vali": 78,
    "Hasan": 90
}
ism=input("Talaba ismi = ")
ball=int(input("Yangi bahosi = "))

if ism in grades:
    grades[ism]=ball
    print(grades)
else:
    print("Bunday talaba topilmadi")
