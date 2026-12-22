n = int(input())
sum=0
for son in range(2, n):          
    tub = True                   
    for d in range(2, son):      
        if son % d == 0:         
            tub = False
    if tub:
        sum = sum + 1

print(sum)