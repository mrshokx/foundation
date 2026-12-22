sonlar=[7, 8, 1, 3, 4, 6, 7, 5]
new=sonlar.copy()
end=[]
for index, son in enumerate(new):
    if index%2==0:
        end.append(son**2)
    elif index%2!=0:
        end.append(son**3)

print(end)