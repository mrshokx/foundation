salaries = {"Ali": 5000000, 
        "Vali": 5500000, 
        "Hasan": 6200000, 
        "Madina": 4900000, 
        "Rustam": 5800000
}
sum=0
for i in salaries.values():
    sum=sum+i

print(f"O'rtacha ish xaqqi: {sum//len(salaries)} so'm")