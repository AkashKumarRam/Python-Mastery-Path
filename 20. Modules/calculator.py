def addition(a: int, b: int) -> int:
    return a + b


def subtraction(a: int, b: int) -> int:
    return a - b


def multiply(a: int, b: int) -> int:
    return a * b


def division(a: int, b: int) -> float:
    return a / b


# Jodi jano kono variable er value konodino change hobena tahole oi variable
# take capital letter e likhbe
PI = 3.14

"""
__name__ er mode by default __main__ value thake. Jodi amra ei file take
onno kothau use kori tahole nicher print gulou onno file e run korbe, jeta
amra chaichi na tai etake atkanor jonno amra __name__ er use korbo.
"""
if __name__ == "__main__":
    print(f"Calculator file __name__ is = {__name__}")
    print("Testing this code - START")
    result = addition(10, 70)
    print(f"Addition answer = {result}")
    print("Testing this code - END")
