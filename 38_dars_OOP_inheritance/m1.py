class Employee:
    def __init__(self, surname, position, salary):
        self.surname=surname
        self.position=position
        self.salary=salary
    def __str__(self):
        return f"# Yangi ishchi yaratildi: {self.surname}, lavozimi: {self.position}, oyligi: {self.salary}"

# Klassdan foydalanish
ishchi = Employee("Aliyev", "Muhandis", 8000)
# Yangi ishchi yaratildi: Aliyev, lavozimi: Muhandis, oyligi: 8000

class EnterpriseEmployee(Employee):
    def __init__(self, surname, position, salary, rating):
        super().__init__(surname, position, salary)
        self.rating=rating
    def oshirilgan_oylik(self):
        bonus=0
        if 60<=self.rating<75:
            bonus=self.salary*1.2
        elif 75 <= self.rating < 90:
            bonus=self.salary*1.4
        elif 90 <= self.rating <= 100: 
            bonus=self.salary*1.6
        else:
            bonus=0
            print("# Xatolik: Reyting 0–100 oralig‘ida bo‘lishi kerak")
        return bonus

# Klassdan foydalanish
enterprise_ishchi = EnterpriseEmployee("Karimov", "Boshliq", 10000, 80)
# Yangi ishchi yaratildi: Karimov, lavozimi: Boshliq, oyligi: 10000, reyting: 80
print(enterprise_ishchi)
print(f"Oshirilgn oylik: {enterprise_ishchi.oshirilgan_oylik()}")
# Reyting 80 bo'lgani uchun oylik +40% hisoblanadi, natija: 14000
# Asl oylik salary o'zgarmaydi: 10000
# Reyting xatolik holati
xato_ishchi = EnterpriseEmployee("Xusanov", "Mutaxassis", 9000, 105)
print(xato_ishchi)
print(xato_ishchi.oshirilgan_oylik())
# Xatolik: Reyting 0–100 oralig‘ida bo‘lishi kerak