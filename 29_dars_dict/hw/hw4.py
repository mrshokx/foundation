prices = {
    "Laptop": 700,
    "Phone": 350,
    "Camera": 500
}
maxi=max(prices, key=prices.get)
print(f"Eng qimmat mahsulot : {maxi}")
print(f"Narxi : {prices[maxi]}")