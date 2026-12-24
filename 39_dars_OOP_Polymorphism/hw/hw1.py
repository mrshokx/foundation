class Employee:
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
    def get_task(self):
        return "Xodim o'z vazifasini bajaradi"
    def calculate_salary(self):
        return self.salary

class Worker(Employee):
    def get_task(self):
        return "Umumiy ishlab chiqarish ishlarini bajaradi"
    def calculate_salary(self):
        return self.salary
class Programmer(Employee):
    def get_task(self):
        return "Kod yozadi va dastur yaratadi"
    def calculate_salary(self):
        return self.salary*1.2

class Accountant(Employee):
    def get_task(self):
        return "Hisob-kitob va moliyani yuritadi"
    def calculate_salary(self):
        return self.salary*1.15

# Klassdan foydalanish

ishchi = Worker("Ali", 3_000_000)
print(ishchi.get_task())
# Umumiy ishlab chiqarish ishlarini bajaradi

print(ishchi.calculate_salary())
# 3000000

dasturchi = Programmer("Bekzod", 10_000_000)
print(dasturchi.get_task())
# Kod yozadi va dastur yaratadi

print(dasturchi.calculate_salary())
# 12000000

buxgalter = Accountant("Malika", 8_000_000)
print(buxgalter.get_task())
# Hisob-kitob va moliyani yuritadi

print(buxgalter.calculate_salary())
# 9200000