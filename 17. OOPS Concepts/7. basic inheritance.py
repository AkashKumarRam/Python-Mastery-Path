class Vehicle:

    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f"{self.brand} starting up....")


class Car(Vehicle):

    def drive(self):
        print(f"{self.drive} is driving")


car1 = Car("Toyota")
car1.start()
car1.drive()
