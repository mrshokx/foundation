try:
    son = int(input("Son kiriting: "))
    n=100/son
except ValueError:
    print("Iltimos, butun son kiriting!")
except ZeroDivisionError:
    print("Maxrajga nol(0) yozish mumkin emas")
else:
    print(n)