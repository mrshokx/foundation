old=['a', 'b']
new=[]
for x, char in enumerate(old, start=0):
    new.append((x, char))
print(new)