class Student:

    def __init__(self, name: str) -> None:
        self.__name: str = name

    # Traditional way to make getter and setter
    def get_name(self):
        return self.__name

    def set_name(self, new_name: str):
        self.__name = new_name


student1 = Student("Akash")
print(student1.get_name())

student1.set_name("Monu")
print(student1.get_name())
