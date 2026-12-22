try:
    son=int(input("Yoshingizni kiriting: "))
except ValueError:
    print("Butun son kiriting!")
else:
    print(f"Yoshingiz: {son}")
