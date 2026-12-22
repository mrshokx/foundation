import json

with open("weather.json", encoding="utf-8") as f:
    orders=json.load(f)
ortacha=0
for order in orders:
    ortacha+=order["temperature"]
    print(order)

sovuq=min(orders, key=lambda order: order["temperature"])
issiq=max(orders, key=lambda order: order["temperature"])

print("\nEng sovuq shahar nomi: ", sovuq["city"])
print("Eng issiq shahar nomi: ", issiq["city"])
print("\nO'rtacha xarorat: ", ortacha/len(orders))