numbers=["+998901234567", 
        "+375291234567", 
        "+998991112233", 
        "0901234567"
]
uzb_n=list(filter(lambda x : x[0:4]=="+998" , numbers))

print(uzb_n)