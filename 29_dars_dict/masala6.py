employees = {"Anvar": "Dasturchi", "Madina": "HR", "Rustam": "Menejer"}
search_employee = input("Ism = ")
if search_employee in employees:
    print(f"{search_employee} lavozimi: {employees[search_employee]}")
else:
    print("Bunday ism mavjud emas")