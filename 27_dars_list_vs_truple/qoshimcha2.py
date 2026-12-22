items= [
    (1,2,3),
    (4,5,6),
    (7,8,9)
]
new=[]                #yemadi bunisi
for i in items:       #pastdagisi togri
    for j in i:
        i=list(i)
        i.sort(reverse=True)
        new.append(i)
        
print(new)
#shunisi togri ekan

items = [
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
]
result = []
for t in items:
    new_t = (t[-1],) + t[1:-1] + (t[0],)
    result.append(new_t)

print(result)