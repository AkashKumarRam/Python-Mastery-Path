class Student:

    def __init__(self, name: str) -> None:
        self.__name: str = name

    # Eta new way getter and setter er ar eta ektu besi secure
    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, new_name: str):
        if new_name != "":
            self.__name = new_name


student1 = Student("Akash")
print(student1.name)

student1.name = "Abhash"
print(student1.name)
