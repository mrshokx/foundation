with open("ismlar.txt", "w") as data:
    for i in range(5):
        ism=input(f"{i+1}-ismni kiriting: ")
        data.write(ism+"\n")

with open("ismlar.txt") as dataa:
    ismlar=dataa.read()
print(ismlar)