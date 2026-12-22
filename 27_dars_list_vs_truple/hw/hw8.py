text=["ada", 212, False, 4567, "aziza"]

for i in text:
    s=str(i)
    if s==s[::-1]:
        print(f"{i} -> palindrom")
    else:
        print(f"{i} -> palindrom emas")
