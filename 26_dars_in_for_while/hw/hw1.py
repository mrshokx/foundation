n = int(input())

if n < 0:
    print(False)
else:
    asl = n          
    teskari = 0

    while n > 0:
        raqam = n % 10                 
        teskari = teskari * 10 + raqam 
        n = n // 10                  

    print(asl == teskari)