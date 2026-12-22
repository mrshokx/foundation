import json

with open("categories.json") as f:
    items=json.load(f)
categories=items.get("categories")

category=max(categories,key=lambda x: len(categories[x]))
print(category)