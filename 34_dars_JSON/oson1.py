import json

with open("people.json") as data:
    item=json.load(data)
people=[i["name"] for i in item["people"]]
print(people)