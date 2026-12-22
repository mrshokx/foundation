matn=input("Matn kiriting:")
hisob={}
for soz in matn.split():
    hisob.setdefault(soz, 0)
    hisob[soz]+=1

print(hisob)