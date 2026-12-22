store = {
    "olma": 5000,
    "banan": 7000
}
nomi=input("Mahsulot nomi = ")
narxi=int(input("Mahsulot narxi = "))

if nomi in store:
    print("Bunday mahsulot mavjud")
else:
    store[nomi]=narxi
    print(store)