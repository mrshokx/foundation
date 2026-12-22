branch1 = ("olma", "banan", "shaftoli")
branch2 = ("banan", "olma", "uzum")
branch3 = ("shaftoli", "anjir", "banan")

branch1=list(branch1)
branch2=list(branch2)
branch3=list(branch3)

items=branch1+branch2+branch3
items=set(items)
print(items)