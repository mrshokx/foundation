sonlar=[3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
nol=[]
for i in sonlar:
    if i==0:
        nol.append(i)
j=0
while j in sonlar:
    sonlar.remove(j)

sonlar.extend(nol)
print(sonlar)