class Animal:
    def breath(self):
        print("Breathing....")


class Mammal(Animal):
    def feed_young(self):
        print("Feeding Young...")


class Dog(Mammal):
    def bark(self):
        print("Woof!")


dog = Dog()
dog.breath()
dog.feed_young()
dog.bark()
