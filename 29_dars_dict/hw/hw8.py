orders = [
    {"customer": "Ali", "amount": 15000},
    {"customer": "Vali", "amount": 22000},
    {"customer": "Ali", "amount": 8000}
]
result={}

for i in orders:
    ism=i["customer"]
    sum=i["amount"]
    if ism in result:
        result[ism]+=sum
    else:
        result[ism]=sum

print(result)