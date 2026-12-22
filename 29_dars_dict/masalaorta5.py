stock = {"olma": 10, "banan": 0, "uzum": 5, "nok": 0, "shaftoli": 3}
tugagan=[]
for nom, soni in stock.items():
    if soni==0:
        tugagan.append(nom)

print(f"Tugagan mahsulotlar: {','.join(tugagan)}")