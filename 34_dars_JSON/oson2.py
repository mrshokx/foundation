import json

with open("users.json") as f:
    data = json.load(f)
peoples_age=[i["age"] for i in data["users"]]

print(sum(peoples_age))