son=int(input("son ="))
sum = 0
for i in range(1, son):        
    if son % i == 0:           
        sum = sum + i

if sum == son:
    print("Perfect")
else:
    print("Not Perfect")


