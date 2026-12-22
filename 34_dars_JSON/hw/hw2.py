import json

with open("menu.json", encoding="utf-8") as f:
    menu=json.load(f)

max_name=""
max_price=0
min_name=""
min_price=100000

for food in menu:
    print(f"{food["category"]} - {food["price"]}")
print()
for food in menu:
    if food["category"] == "Pizza":
        print(food["name"])

for food in menu:
    if food["price"]>max_price:
        max_price=food["price"]
        max_name=food["name"]
    if food["price"]<min_price:
        min_price=food["price"]
        min_name=food["name"]

# cheap = min(menu, key=lambda food: food["price"])
# expensive = max(menu, key=lambda food: food["price"])

print("\nEng arzon taom: ", min_name, min_price)
print("Eng qimmat taom: ", max_name, max_price)