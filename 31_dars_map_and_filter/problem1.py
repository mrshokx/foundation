students=[
  {"name": "Ali", "score": 65},
  {"name": "Vali", "score": 80},
  {"name": "Madina", "score": 72}
]
ikkichi=list(filter(lambda x:x["score"]>=70, students))
name=list(map(lambda i:i["name"], ikkichi))
print(name)