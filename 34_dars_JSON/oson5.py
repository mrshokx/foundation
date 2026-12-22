import json

with open("contacts.json") as f:
    items=json.load(f)
items=items["contacts"]
numbers=[i["phone"] for i in items]
print(numbers)