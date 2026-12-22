# 1. Figurali qavs bilan yaratish
mevalar = {"olma", "nok", "uzum"}
print(mevalar)   # {'olma', 'uzum', 'nok'} — tartib kafolatlanmaydi

# 2. set() konstruktori bilan
sonlar = set([1, 2, 3, 2, 1])
print(sonlar)    # {1, 2, 3} — takrorlar yo'qoldi!

# 3. Stringdan set yaratish
harflar = set("salom")
print(harflar)   # {'s', 'a', 'l', 'o', 'm'}

# 4. Bo'sh set (muhim: {} bo'sh dict yaratadi!)
bosh_set = set()
bosh_dict = {}              # Bu SET EMAS, dict!
print(type(bosh_set))  # <class 'set'>
print(type(bosh_dict)) # <class 'dict'>

# 5. Set comprehension
kvadratlar = {x**2 for x in range(6)}
print(kvadratlar)   # {0, 1, 4, 9, 16, 25}