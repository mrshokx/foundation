import json

with open("births.json") as f:
    items=json.load(f)
items=items["people"]
admin=[i["name"] for i in items if i["birth_year"]>1990]
print(admin)