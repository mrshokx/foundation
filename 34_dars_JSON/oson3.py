import json
from tabulate import tabulate

with open("products.json") as f:
    items=json.load(f)

for i in items["products"]:
    print(i["name"] + ":", i["price"])

# item=items["products"]
# print(tabulate(item, headers="keys"))