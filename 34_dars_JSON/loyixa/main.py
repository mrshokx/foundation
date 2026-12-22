from quiz import start_quiz

def main():
    while True:
        try:
            print("\n======= PYTHON TEST TIZIMI ======")
            print("1. Testni boshlash")
            print("2. Chiqish")
            tanlov=int(input("Tanlovingiz (1/2): "))
            if tanlov==1:
                start_quiz()
            elif tanlov==2:
                print("Dasturdan chiqildi. Raxmat")
                break
            else:
                print("Faqat 1 yoki 2 ni tanlang!")
        except ValueError:
            print("Faqat son kiriting!")
        except KeyboardInterrupt:
            print("\nDastur to'xtatildi.")
            break
main()