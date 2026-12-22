arr=(1, 'a', 3.5, 2)
new=[]
for i in arr:
    if type(i)==int:
        new.append(i)

new=tuple(new)
print(new)