A=int(input("A = "))
if A<2:
    print("Tub son emas")
else:
    i=2
    tub=True
    while i<A:
        if A%i==0:
            tub = False
            break
        i=i+1
    if tub:
        print("Tub son")
    else:
        print("Tub emas")    

