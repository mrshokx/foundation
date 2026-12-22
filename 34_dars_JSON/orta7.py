import json

with open("user.json") as f:
    items=json.load(f)
items=items["users"]
admin=[i["name"] for i in items if i["role"]=="admin"]
print(admin)
