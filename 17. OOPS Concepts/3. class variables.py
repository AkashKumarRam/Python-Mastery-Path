class Student:
    school = "Kumud Kumari Institution"

    def __init__(self, name: str) -> None:
        self.name = name


student1 = Student("Akash")
student2 = Student("Anjali")

# Instance Variable
print(student1.name)
print(student2.name)

# Class Variable
print(student1.school)
print(student2.school)

print(Student.school)

# Ekhane only student1 er school name change hobe. Class variable e change hobena
# student1.school = "Banitirtha"

# Only way to change class variable
Student.school = "West End High School"

print(student1.school)
print(student2.school)
print(Student.school)
