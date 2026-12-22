import json

with open("students.json") as f:
    items=json.load(f)
items=items["students"]

for i in items:
    ball=round(sum(i["grades"])/len(i["grades"]),1)
    print(i["name"]+":",ball)

