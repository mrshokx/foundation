open("users.txt", "a").close()

def royxat_otish():
    user=input("Yangi login kiriting: ")
    with open("users.txt") as fayl:
        royxat=fayl.read().split("\n")
    for qator in royxat:
        if qator.split("|")[0]==user:
            print("Bu login band!")
            return
    pas=input("Parol oylab toping: ")
    with open("users.txt", "a") as fayl:
        fayl.write(f"{user}|{pas}\n")
    print("\nRo'yxatdan o'tdingiz!")

def tizim_kirish():
    login=input("Loginni kiriting: ")
    parol=input("Parolni kiriting: ")
    with open("users.txt") as fayl:
        royxat=fayl.read().split("\n")
    if f"{login}|{parol}" in royxat:
        print("Tizimga muvaffaqiyatli kirdingiz😎")
    else:
        print("\nLogin yoki parol xato")
        print("Tizimga kirilmadi\n")

while True:
    print("\nTizimga xush kelibsz\n")
    print("1-Ro'yxatdan o'tish")
    print("2-Tizimga kirish")
    print("0-Chiqish")
    n=int(input("Tanlov: "))
    if n==1:
        royxat_otish()
    elif n==2:
        tizim_kirish()
    elif n==0:
        print("Xayr\n")
        break
