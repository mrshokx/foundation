items=[
    (15000000,"12:00",1), 
    (20000000,"19:00",2)
]
vaqtli=[]
natija=[]

for i in items:
    if i[0]>10000000:        
        vaqtli.append((i[1], i[0], i[2]))  

vaqtli.sort(reverse=True)                

for i in vaqtli:
    natija.append((i[1], i[0], i[2]))     

print(natija)