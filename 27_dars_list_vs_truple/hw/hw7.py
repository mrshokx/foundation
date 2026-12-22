sonlar1=[1, 1, 3, 4, 4, 5, 6, 7]
sonlar2=[0, 1, 2, 3, 4, 4, 5, 7, 8]
new=[]
sum=0
for i in sonlar1:
    new.append(i)
for i in sonlar2:
    new.append(i)
for i in new:
    sum=sum+i

n=len(new)
print(sum/n)