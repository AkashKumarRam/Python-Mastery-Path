class Animal:
    def speak(self):
        print("Animal is Speaking")


class Dog(Animal):
    def speak(self):
        super().speak()
        print("Dog is barking")


"""
super() = jodi child and parent class er 2 ta method same name er hoi, tahole
sobsomoi child class er method tai use hobe. Ei somoi jodi chau je parents
class er method tau call hoi ar use hoi tahole super() keyword use korbe
"""
"""
Method Overriding = Parent class e akta method banano chilo kintu inherit
class e same method thakle, sobsomoi inherit class er method tai use hoi.
eke method overriding bola hoi.
"""
animal1 = Dog()
animal1.speak()
