Asosiy= ["song1","song2","song3"]
Sevimli= ["song2","song4"]
Asosiy=set(Asosiy)
Sevimli=set(Sevimli)

sevilgan=Sevimli.difference(Asosiy)
umumiy=Asosiy.intersection(Sevimli)
print("Faqat sevilmi =", sevilgan)
print("Umumiy =", umumiy)