harflar = ['p', 'q']
n = 5
new = []

for i in range(1, n + 1):
    for j in harflar:
        new.append(j + str(i))

print(new)