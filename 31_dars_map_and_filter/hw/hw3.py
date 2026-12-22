menu=[
    ("Burger", False), 
    ("Salad", True), 
    ("Soup", True), 
    ("Steak", False)
]
natija=list(filter(lambda x : x[1], menu))
javob=list(map(lambda x : x[0], natija))
print(javob)