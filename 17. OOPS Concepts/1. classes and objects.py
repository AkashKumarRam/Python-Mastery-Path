class Student:

    # Class er vetorer variable guloke (Attributes) bola hoi
    # roll_no = 0
    # name = ""
    # gender = ""
    # age = 0

    """
    __init__ method = Initializer/Contructor = eta value ke initialize
    korte sahajjo kore
    """

    def __init__(self, roll_no: int, name: str, gender: str, age: int) -> None:
        self.roll_no = roll_no
        self.name = name
        self.gender = gender
        self.age = age

    """
    "self" = self keyword ki kore, je object function take call korbe sei
    object ta self er bhetore chole asbe
    """

    """
    Akta function jokhon amra class er bhetore banabo tokhon amra okey
    function bolbona. Tokhon eke amra "Methods" bolbo
    """

    # Better way to set variable
    # def set_details(self, roll_no: int, name: str, gender: str, age: int) -> None:

    #     self.roll_no = roll_no
    #     self.name = name
    #     self.gender = gender
    #     self.age = age

    # def set_details(self):
    #     self.roll_no = int(input("Enter your roll number = "))
    #     self.name = input("Enter your name = ")
    #     self.gender = input("Enter your gender number = ")
    #     self.age = int(input("Enter your age = "))

    def display_details(self) -> None:
        print(f"Roll no is = {self.roll_no}")
        print(f"Roll no is = {self.name}")
        print(f"Roll no is = {self.gender}")
        print(f"Roll no is = {self.age}")


student1 = Student(1, "Akash", "Male", 26)
student1.display_details()

# Object/Instance - bola hoi
# student1 = Student()

# student1.set_details()

# Nicher etobar set na kore uporer methods diye easily value set hoi
# student1.roll_no = 1
# student1.name = "Akash"
# student1.gender = "Male"
# student1.age = 27

# student1.display_details()

# Nicher etobar print na likhe amra easily uporer method use korte pari
# print(student1)
# print(student1.roll_no)
# print(student1.name)
# print(student1.gender)
# print(student1.age)

# student3 = Student()
# student3.set_details(1, "Akash", "Male", 27)
# student3.display_details()

print("-----------------")

"""
Student1 and Student2 duto alada alada address e save hoyeche. Duto 
completely ake oporer theke isolated ache. Student2 jane na Student1 er
bhetore ki ache ar Student1 janena Student2 er bhetore ki ache.
Eta onek secure, era ake oporer sathe data sharing korena
"""
# student3 = Student()

# print(student3)
# print(student3.roll_no)
# print(student3.name)
# print(student3.gender)
# print(student3.age)
