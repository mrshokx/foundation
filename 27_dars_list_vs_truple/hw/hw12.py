sonlar=[[2, 15, 4], 
        [19, 24, 11], 
        [7, 9, 5], 
        [10, 3, 1]
        ]
for son in sonlar:
    for i in range(len(son)):
        if i%2!=0:
            son[i]=son[i]**2
print(sonlar)
