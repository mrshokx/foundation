for i in range(10,99):
    soni = 0
    for k in range(1, i+1):
        if i % k==0:
            soni = soni + 1
    if soni == 2:
        i=str(i)
        tes = int(i[::-1])
        i = int(i)
        son = 0
        if tes > i:
            for j in range(1, tes+1):
                if tes % j==0:
                    son = son + 1
            if son == 2:
                print(f"{i} <-> {tes}")

