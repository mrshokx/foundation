text="Salom Dunyo!"
with open("test.txt" ,"w") as data:
    data.write(text)
with open("test.txt") as data:
    nom=data.read()
print(len(nom))