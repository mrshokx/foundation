arr = [1, 'abcd', 3, 1.2, 4, 'xyz', 5, 'pqr', 7, -5, -12.22]
sum=0
for i in arr:
    if type(i)==int:
        sum+=1
print(sum)