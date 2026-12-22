nums=[-4, 0, 5]
def absolyut(n):
    if n>=0:
        return n
    else:
        return -n
    
nums=list(map(absolyut ,nums))
print(nums)