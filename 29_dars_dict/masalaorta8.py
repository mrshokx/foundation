resignations = [2020, 2021,2021, 2020, 2019, 2021, 2021, 2020, 2019, 2020, 2021, 2019]
yillar={}

for i in resignations:
    if i not in yillar:
        yillar[i] = 1
    else:
        yillar[i] += 1

kop = max(yillar, key=yillar.get)
print(f"Eng ko'p xodim ketgan yil: {kop} ({yillar[kop]} ta)")