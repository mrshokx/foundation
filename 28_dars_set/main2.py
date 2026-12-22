talabalar = {"Ali", "Vali", "Soli"}

# ── QO'SHISH ──
talabalar.add("Holi")      # bitta qo'shish
talabalar.update(["Zafar", "Kamol"])  # bir nechta qo'shish
print(talabalar)

# ── O'CHIRISH ──
talabalar.remove("Vali")   # mavjud bo'lmasa → KeyError!
talabalar.discard("Noma'lum")  # mavjud bo'lmasa → xato yo'q

# pop() — tasodifiy elementni o'chirib qaytaradi
chiqarilgan = talabalar.pop()
print(f"Chiqarildi: {chiqarilgan}")

# clear() — hammasini o'chirish
vaqtinchalik = {1, 2, 3}
vaqtinchalik.clear()
print(vaqtinchalik)   # set()