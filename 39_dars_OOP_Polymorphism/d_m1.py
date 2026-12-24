class Product:
    def __init__(self, name, price):
        self.name=name
        self.price=price
    def __add__(self, other):
        return self.price+other.price
    def __sub__(self, other):
        return self.price-other.price
    def __mul__(self, other):
        return self.price*other
    def __truediv__(self, other):
        return round(self.price/other.price, 3)

p1 = Product("Olma", 3000)
p2 = Product("Banan", 5000)
print(p1 + p2)   # 8000
print(p2 - p1)   # 2000
print(p1 * 3)    # 9000
print(p2 / p1)   # 1.66...