class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    """
    By default amra jodi kono class ke print korai tahole or address ta dei
    kintu amra jodi chai by default behaviour change kore kono custom jinis
    bebohar korte chai tahole amader Dunder method use korte hobe (__str__)
    Dunder method. Eta override kore de default value ke. Ar must be noted
    eta always String return korbe
    """

    def __str__(self) -> str:
        return f"({self.x}.{self.y})"

    """
    Etau same str method er motoi kaj kore. Jodi kono developer chai ektu
    detailed information gather korte tahole __repr__ use korbe ar nahole
    normally __str__ ei use korbe
    """

    def __repr__(self):
        return f"(x={self.x}, y={self.y})"


p1 = Point(3, 4)
p2 = Point(10, 20)
print(p1)
print(p2)
print(repr(p1))
