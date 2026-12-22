sonlar=(1, 2, 3, 4)
new=[]
for i in sonlar:
    if i%2!=0:
        new.append(i)

new=tuple(new)
print(new)