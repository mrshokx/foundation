son=int(input())

a=son//1000
b=son//100%10
c=son//10%10
d=son%10

if a==d and b==c:
    print(True)
else :
    print(False)