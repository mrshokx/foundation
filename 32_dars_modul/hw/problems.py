import random
import math
def savol_yarat(daraja):
    """Darajaga qarab tasodifiy misol tuzadi va (misol, to'g'ri javob) qaytaradi."""
    if daraja == 1:
        amal = random.choice(["+", "-", "*", "/"])
    else:
        if random.randint(1, 10) <= 7:
            amal = random.choice(["+", "-", "*", "/"])     
        else:
            amal = random.choice(["^", "√"])
    if amal == "+":
        a = random.randint(1, 50)
        b = random.randint(1, 50)
        return f"{a} + {b}",a+b

    elif amal == "-":
        a = random.randint(1, 50)
        b = random.randint(1, a)          
        return f"{a} - {b}", a-b

    elif amal == "*":
        a = random.randint(2, 12)
        b = random.randint(2, 12)
        return f"{a} * {b}", a*b

    elif amal == "/":
        b = random.randint(2, 10)
        javob = random.randint(1, 10)
        a = b * javob                     
        return f"{a} / {b}", javob

    elif amal == "^":
        a = random.randint(2, 5)
        b = random.randint(2, 3)
        return f"{a} ^ {b}" , int(math.pow(a,b))   
    else:
        son = random.randint(2, 12)
        return f"√{son * son}", int(math.sqrt(son*son)) 