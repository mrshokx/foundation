User1= ["Ali","Vali","Sardor"]
User2= ["Ali","Jasur","Vali"]

User1=set(User1)
User2=set(User2)

umumiy=User1.intersection(User2)
faqat_1=User1.difference(User2)
faqat_2=User2.difference(User1)

print(sorted(umumiy))
print(list(faqat_1))
print(list(faqat_2))