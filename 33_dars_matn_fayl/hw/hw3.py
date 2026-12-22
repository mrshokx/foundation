import datetime

open("expenses.txt", "a").close()
def new_xarajat():
    print("\nXarajat qo'shish bo'limi!\n")
    narx=input("Summa kiriting: ")
    hozir=datetime.datetime.now()
    sana=hozir.strftime("%Y-%m-%d")
    with open("expenses.txt", "a") as fayl:
        fayl.write(f"{sana}|{narx}\n")

def xarajat_umumiy():
    jami=0
    with open("expenses.txt") as fayl:
        s=fayl.readlines()
        for i in s:
            i=i.split("|")[1]
            i=int(i)
            jami+=i
    print(f"\nUmumiy summa: {jami}")

while True:
    print("\nXush kelibsz\n")
    print("1-Yangi xarajat qo'shish")
    print("2-Umumiy xarajatni ko'rish")
    print("0-Chiqish")
    n=int(input("Tanlov: "))
    if n==1:
        new_xarajat()
    elif n==2:
        xarajat_umumiy()
    elif n==0:
        print("Xayr\n")
        break
