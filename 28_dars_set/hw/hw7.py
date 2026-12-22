matn="Ali va Vali maktab uchun kitob bilan keldi"
yordamchi={"va","bilan","uchun"}
tozalangan=[]
noyob=set()

for soz in matn.split():              
    if soz.lower() not in yordamchi:  
        tozalangan.append(soz)
        noyob.add(soz.lower())

print("Tozalangan=", tozalangan)
print("Noyob_soni=", len(noyob))