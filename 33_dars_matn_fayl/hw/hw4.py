open("grades.txt","a").close()
def new_baho():
    ism=input("Ismi: ")
    baho=input("Bahosi: ")
    with open("grades.txt","a") as fayl:
        fayl.write(f"{ism}|{baho}\n")

def ortacha_baho():
    ortacha=0
    with open("grades.txt") as fayl:
        ball=fayl.readlines()
        for i in ball:
            i=int(i.split("|")[1])
            ortacha+=i
        ortacha=ortacha/len(ball)
    print(f"\nO'rtacha baho: {ortacha}")

while True:
    print("\n1-Yangi baho qo'shish")
    print("2-O'rtacha bahoni hisoblash")
    print("0-Chiqish")
    n=int(input("Tanlov: "))
    if n==1:
        new_baho()
    elif n==2:
        ortacha_baho()
    elif n==0:
        print("\nXayr\n")
        break