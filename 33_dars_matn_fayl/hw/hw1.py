open("contacts.txt", "a").close()

def kontakt_qosh():
    ism=input("Ism kiriting: ")
    tell=input("Tell nomer: ")
    with open("contacts.txt", "a") as fayl:
        fayl.write(f"{ism}|{tell}\n")
        print("\nSaqlandi👌\n")

def kontakt_korish():
    with open("contacts.txt", "r") as fayl:
        item=fayl.read()
    print(item)

while True:
    print("CONTACTS ga xush kelibsz")
    print("\n1.Qo'shish  2.Ko'rish  0.Chiqish")
    n=int(input("Tanlovingiz: "))
    if n==1:
        kontakt_qosh()
    elif n==2:
        kontakt_korish()
    elif n==0:
        print("Xayr🙋‍♂️")
        break
