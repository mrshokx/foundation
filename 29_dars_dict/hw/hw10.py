products = {
    "Laptop": 700,
    "Mouse": 25,
    "Phone": 350,
    "Camera": 500,
    "Keyboard": 45
}
new={}
for nomi,narxi in products.items():
    if narxi <100:
        new[nomi]=narxi

print(new)