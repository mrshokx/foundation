employees = {
    "101": "Ali",
    "102": "Bobur",
    "103": "Madina"
}

id=input("ID kiriting: ")
if id in employees:
    employees.pop(id)
    print(employees)
else:
    print("Bunday ID topilmadi")
    print(employees)