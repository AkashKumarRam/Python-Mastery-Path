class Student:

    def __init__(self, name: str, age: int, marks: list[int]) -> None:

        self.name: str = name
        self.age: int = age
        self.marks: list[int] = marks

    def total(self) -> int:
        return sum(self.marks)

    def average(self) -> float:
        return sum(self.marks) / len(self.marks)

    def grade(self) -> None:

        avg = self.average()

        if avg >= 90:
            print("A")
        elif avg >= 50 and avg <= 90:
            print("B")
        else:
            print("C")


student1 = Student("Akash", 27, [97, 94, 91])

total = student1.total()
print(f"Your total number is = {total}")

average = student1.average()
print(f"Your average marks is = {average}")

student1.grade()
