n = int(input())
a = 0            
b = 1            
yigindi = 0
for i in range(n):
    if a % 2 == 0:           
        yigindi = yigindi + a

    keyingi = a + b          
    a = b                    
    b = keyingi

print(yigindi)