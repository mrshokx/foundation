A=int(input("A = "))
B=int(input("B = "))
C=int(input("C = "))

a=A+B
b=B+C
c=C+A

if a>b and a>c :
    print(a)
if b>a and b>c :
    print(b)
if c>a and c>b :
    print(c)