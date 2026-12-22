Togri= ("A","B","C","D")
Talaba= ["A","C","C","B"]
mos=set()

for i in range(len(Togri)):
    if Talaba[i]!=Togri[i]:
        mos.add(i+1)

foiz=(len(mos)*100//len(Togri))
print("Xato_foiz=", foiz)
print("Xato_savollar=", mos)