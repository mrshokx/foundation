for i in range(1,1000):
    soni = 0
    for k in range(1, i+1):
        if i % k==0:
            soni = soni + 1
    if soni == 9:
        print(i,end=" ")

