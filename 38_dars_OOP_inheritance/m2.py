class Person:
    def __init__(self, name, address):
        self.name=name
        self.address=address
    def get_name(self):
        return self.name
    def get_address(self):
        return self.address
    def set_address(self, new_address):
        self.address=new_address
    def __str__(self):
        return f"{self.name} ({self.address})"

# Klassdan foydalanish
person = Person("Ali Valiyev", "Toshkent")
print(person)
# Ali Valiyev (Toshkent)
person.set_address("Samarqand")
print(person.get_address())
# Samarqand

class Student(Person):
    def __init__(self, name, address):
        super().__init__(name, address)
        self.courses={}
        self.mentor=None
    def add_course_grade(self, course, grade):
        if grade < 0 or grade > 100:
            print("Xatolik! (0-100)oraligida bolishi kere")
        else:
            self.courses[course]=grade
    def assign_mentor(self, teacher):
        self.mentor=teacher
        teacher.add_student(self)
    def print_grades(self):
        for course, grade in self.courses.items():
            print(f"{course} : {grade}")
    def get_average_grade(self):
        if len(self.courses)==0:
            return 0
        orta=0
        for _, grade in self.courses.items():
            orta+=grade
        orta=orta/len(self.courses)
        return orta
    def calculate_gpa(self):
        if len(self.courses)==0:
            return 0
        gpa=0
        for _, grade in self.courses.items():
            if grade>=90:
                gpa+=4
            elif grade>=80:
                gpa+=3
            elif grade>=70:
                gpa+=2
            elif grade>=60:
                gpa+=1
        gpa=gpa/len(self.courses)
        return gpa
    def __str__(self):
        if self.mentor==None:
            return f"Student: {self.name} ({self.address}) | Mentor: None"
        return f"Student: {self.name} ({self.address}) | Mentor: {self.mentor.name}"

# Klassdan foydalanish
student = Student("Madina Karimova", "Samarqand")
student.add_course_grade("Matematika", 95)
student.add_course_grade("Fizika", 85)
print(student.get_average_grade())
# 90.0
print(student.calculate_gpa())
# 3.5
print(student)
# Student: Madina Karimova (Samarqand) | Mentor: None

class Teacher(Person):
    def __init__(self, name, address):
        super().__init__(name, address)
        self.courses=[]
        self.max_courses=3
        self.students=[]
    def add_course(self, course):
        if len(self.courses)>=self.max_courses:
            return False
        self.courses.append(course)
        return True
    def remove_course(self, course):
        if course in self.courses:
            self.courses.remove(course)
    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)
    def list_students(self):
        names=[]
        for student in self.students:
            names.append(student.name)
        print(names)
    def __str__(self):
        return f"Teacher: {self.name} ({self.address}) | Courses: {len(self.courses)}"

# Klassdan foydalanish
teacher = Teacher("Olimjon Sobirov", "Toshkent")
teacher.add_course("Matematika")
teacher.add_course("Fizika")
teacher.list_students()
# []
student.assign_mentor(teacher)
teacher.list_students()
# ['Madina Karimova']
print(teacher)
# Teacher: Olimjon Sobirov (Toshkent) | Courses: 2
