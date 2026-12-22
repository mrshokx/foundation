nums= [8,2,15,6,9,20,13]
new=[]
for i,son in enumerate(nums):
    if i%2==0:
        new.append(son)

new.sort()
print(max(new))        