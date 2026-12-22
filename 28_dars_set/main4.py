A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

# ── BIRLASHMA (Union) ∪ ──
print(A | B)            # {1,2,3,4,5,6,7,8}
print(A.union(B))       # bir xil natija

# ── KESISHMA (Intersection) ∩ ──
print(A & B)            # {4, 5}
print(A.intersection(B))

# ── AYIRMA (Difference) − ──
print(A - B)            # {1, 2, 3}  → A'da bor, B'da yo'q
print(B - A)            # {6, 7, 8}  → B'da bor, A'da yo'q
print(A.difference(B))

# ── SIMMETRIK AYIRMA (Symmetric Difference) △ ──
print(A ^ B)            # {1,2,3,6,7,8} → faqat bittasida bor
print(A.symmetric_difference(B))

# ── O'ZINI O'ZGARTIRUVCHI VARIANTLAR ──
A |= {9, 10}   # A = A | {9,10}
A &= B         # A = A & B
A -= B         # A = A - B
A ^= B         # A = A ^ B