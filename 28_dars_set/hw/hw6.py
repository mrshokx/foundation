Kirganlar= [101,102,103,104]
Chiqqanlar= [102,104]

Kirganlar=set(Kirganlar)
Chiqqanlar=set(Chiqqanlar)

qolgan=Kirganlar.difference(Chiqqanlar)
print(qolgan)