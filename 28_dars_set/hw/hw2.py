Filial1= ["non","sut","shakar","tuxum"]
Filial2= ["sut","tuxum","choy"]

Filial1=set(Filial1)
Filial2=set(Filial2)

bor=Filial1.difference(Filial2)
yoq=Filial2.difference(Filial1)
umumiy=Filial1.intersection(Filial2)

print(list(sorted(bor)))
print(list(sorted(yoq)))
print(list(sorted(umumiy)))