arr = ['abc', 'xyz', "bo'lib", 'aba', '1221']
sum = 0

for i in arr:
    if len(i) >= 2 and i[0] == i[-1]:
        sum += 1

print(sum)