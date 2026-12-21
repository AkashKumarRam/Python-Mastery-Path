"""
Jodi kono class ke abstract class baniye deoa hoi tahole abstract kora
class ke jodi onno kono class inherit kore tahole. Main abstract class
child class guloke force kore abstract class er method guloke use korar
jonno.Ar eta force kore jate amra abstract class er object na banate pari.
Only child class er object banate parbo.
"""

from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def parimeter(self):
        pass


class Rectangle(Shape):
    def __init__(self, l, b):
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b

    def parimeter(self):
        return 2 * (self.l + self.b)


rect = Rectangle(10, 20)
print(rect.area())
print(rect.parimeter())
