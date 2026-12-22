shaharlar = {"Toshkent", "Samarqand", "Buxoro", "Namangan"}

# in / not in operatori
print("Toshkent" in shaharlar)     # True
print("Andijon"  in shaharlar)     # False
print("Buxoro"   not in shaharlar) # False

# len() — elementlar soni
print(len(shaharlar))   # 4

# Tezlik farqi: set vs list
import time

katta_list = list(range(1_000_000))
katta_set  = set(range(1_000_000))

# Set: O(1) — bir zumda!
# List: O(n) — million elementni tekshiradi
print(999_999 in katta_set)   # True (tezkor)