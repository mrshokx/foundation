import json

with open("people.json") as f:
    items=json.load(f)
items=items["people"]
people=max(items, key=lambda i: i["age"])
print(people["name"])