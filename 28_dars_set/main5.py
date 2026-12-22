A = {1, 2, 3}
B = {1, 2, 3, 4, 5}
C = {10, 20}

# issubset() — kichik to'plammi?
print(A.issubset(B))      # True  → A ⊆ B
print(A <= B)             # True  (operator yordamida)

# issuperset() — katta to'plammi?
print(B.issuperset(A))    # True  → B ⊇ A
print(B >= A)             # True

# isdisjoint() — umumiy element yo'qmi?
print(A.isdisjoint(C))    # True  → A ∩ C = ∅
print(A.isdisjoint(B))    # False → umumiy elementlar bor

# copy() — nusxa olish
A_nusxa = A.copy()
A_nusxa.add(99)
print(A)       # {1,2,3} — o'zgarmadi
print(A_nusxa) # {1,2,3,99}