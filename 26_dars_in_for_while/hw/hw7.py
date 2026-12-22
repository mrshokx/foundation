n = int(input())
k = 0
temp = n
while temp > 0:
    k = k + 1
    temp = temp // 10

yigindi = 0
temp = n
while temp > 0:
    raqam = temp % 10
    yigindi = yigindi + raqam ** k
    temp = temp // 10

print(yigindi == n)