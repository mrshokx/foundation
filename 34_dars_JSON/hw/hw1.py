import json

with open("orders.json", encoding="utf-8") as f:
    orders=json.load(f)

max_total = 0
max_name = ""
for order in orders:
    order["items"]
for order in orders:
    total = 0
    for product in order["items"]:
        total = total + product["price"] * product["quantity"]
    print(order["customer_name"], total)
    if total > max_total:
        max_total = total
        max_name = order["customer_name"]
print("\nEng katta buyurtma: ", max_name, max_total)