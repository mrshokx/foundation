def add_to_cart(cart: dict, product: str, price: float, quantity: int) -> None:
    if product not in cart:
        cart[product] = {
            "price": price,
            "qty": quantity
        }
        return "qo'shildi"
    cart[product]["qty"] += quantity
    return "yangilandi"
def total_price(cart: dict):    
    total=0
    for product, feature in cart.items():
        total += (feature["price"] * feature['qty'])
    return total
def remove_from_cart(cart: dict, product: str) -> bool:
    if product in cart:
        del cart[product]
        return True
    else:
        return False
        
cart={}

print(add_to_cart(cart, "Keyboard", 30.0, 1))
print(add_to_cart(cart, "Mouse", 10.0, 2))
print(add_to_cart(cart, "Mouse", 10.0, 1))   # Mouse: qty = 3
print(total_price(cart))   
print(remove_from_cart(cart, "Mouse"))       # -> True
print(remove_from_cart(cart, "Monitor"))     # -> False
print(cart)                  # -> 60.0  (30*1 + 10*3)
print(total_price(cart))                     # -> 30.0