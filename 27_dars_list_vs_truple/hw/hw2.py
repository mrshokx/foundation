arr=[1, 'abcd', 3, 1.2, 4, 'xyz', 5, 'pqr', 7, -5, -12.22]
son=[]
for i in arr:
    if type(i)==int or type(i)==float:
        son.append(i)
   
print(max(son))