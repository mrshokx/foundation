items=[
    ("Ali", "IT"), 
    ("Vali", "HR"), 
    ("Aziza", "IT"), 
    ("Nodir", "Finance")
]

javob=list(filter(lambda x : x[1]=="IT", items))
natija=list(map(lambda x : x[0], javob))
print(natija)