mevalar=["olma", "banan", "gilos"]
try:
    n=int(input("Index kiriting: "))
    print(mevalar[n])
except IndexError:
    print("Bunday index mavjud emas")
except ValueError:
    print("Butun son kiriting!")
