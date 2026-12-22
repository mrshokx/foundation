kodlar=["1234567890123","abc123","12345","9876543210000"]
togri=set()
brak=set()
for i in kodlar:
    if len(i)==13 and i.isdigit():
        togri.add(i)
    else:
        brak.add(i)

print("Togri=", tuple(togri))
print("Brak=", brak)