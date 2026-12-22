def add_order(menu: dict, order: dict, item: str, qty: int) -> None:
    if item in menu:
        if item in order:
            order[item]+=qty
        else :
            order[item]=qty

def calculate_total(menu: dict, order: dict) -> float: 
    sum=0
    for item in order:
        sum+=menu[item]*order[item]
    return sum
def apply_discount(total: float, percent: float) -> float:
    chegirma = total*percent/100
    return -(chegirma-total)

menu = {"Burger": 10.0, "Fries": 4.0}
order = {}
add_order(menu, order, "Burger", 2)
add_order(menu, order, "Fries", 1)
print(order)
total = calculate_total(menu, order)  
print(total)
print(apply_discount(total, 10))  