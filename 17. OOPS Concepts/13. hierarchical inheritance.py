class Animal:

    def __init__(self, name: str) -> None:
        self.name = name

    def breath(self):
        print(f"{self.name} is Breathing...")


class Dog(Animal):

    def bark(self):
        print("Woof")


class Cat(Animal):

    def meow(self):
        print("Meow!")


class Cow(Animal):

    def moo(self):
        print("Mooo!")


animal1 = Dog("Lalu")
animal2 = Cat("Mini")
animal3 = Cow("Lali")

animal1.bark()
animal2.meow()
animal3.moo()

animal1.breath()
animal2.breath()
animal3.breath()
