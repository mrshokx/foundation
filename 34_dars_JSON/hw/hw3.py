import json

with open("tickets.json", encoding="utf-8") as f:
    orders=json.load(f)
jami_orinlar_t=0
jami_orinlar_u=0
for order in orders:
    jami_orinlar_u+=order["seats"]
    if order["from"]=="Tashkent":
        jami_orinlar_t+=order["seats"]
        print(order)
print()
arzon=min(orders, key=lambda order: order["price"])
qimmat=max(orders, key=lambda order:order["price"])
print("\nEng arzon reys: ", arzon)
print("Eng qimmat reys: ", qimmat)
print("\nJami o'rinlar soni(Toshkendan): ", jami_orinlar_t)
print("Jami o'rinlar soni(Barchasi): ", jami_orinlar_u)