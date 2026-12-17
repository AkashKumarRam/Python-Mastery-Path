class Vehicle:

    def __init__(self, brand: str) -> None:
        self.brand = brand


class Car(Vehicle):

    def __init__(self, fuel: str, brand: str) -> None:
        super().__init__(brand)
        self.fuel = fuel

    def display(self):
        print(f"You have a {self.brand} car with {self.fuel} type")


car = Car("Tata", "Petrol")
car.display()
