class Animal:

    def __init__(self, name: str, age: int):
        self.name: str = name
        self.age: int = age

    def speak(self):
        print(f"{self.name} is speaking....")

    def sleep(self):
        print(f"{self.name} is sleeping..")


class Dog(Animal):

    def bark(self):
        print(f"{self.name} is barking...")


animal1 = Dog("Husky", 10)
animal1.speak()
animal1.sleep()
animal1.bark()
print(animal1.name)
print(animal1.age)
